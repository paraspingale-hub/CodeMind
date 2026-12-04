from pathlib import Path
import hashlib
import tempfile
import unittest

from knowledge_base.conversation_memory import ConversationMemory, ChatWindow
from knowledge_base.identity import repository_id
from knowledge_base.personal_preferences import PersonalPreferences


class ConversationMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'repo'
        self.root.mkdir()
        self.memory = ConversationMemory(self.root, repository_id(self.root))

    def test_session_questions_and_isolation(self):
        first = self.memory.session()
        second = self.memory.session()
        self.memory.record(first, 'Where is login?', 'answered')
        self.memory.record(first, 'Where is login?', 'answered')
        self.assertEqual(len(self.memory.context(first)['recent']), 2)
        self.assertEqual(self.memory.context(second)['recent'], [])
        self.assertEqual(self.memory.overview()['repeatedQuestions'][0]['count'], 2)
        self.memory.delete('sessions', first)
        with self.assertRaises(ValueError):
            self.memory.context(first)
        self.assertTrue((self.root / '.codemind' / '.gitignore').is_file())

    def test_question_counts_do_not_persist_transcripts(self):
        self.memory.observe_question('Where is login?')
        self.memory.observe_question('where is login?')
        overview = self.memory.overview()
        self.assertEqual(overview['repeatedQuestions'][0]['count'], 2)
        self.assertEqual(overview['sessions'], [])

    def test_fact_revalidates_source_and_preference_is_outside_repo(self):
        source = self.root / 'auth.py'
        source.write_text('def login(): pass\n')
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        self.memory.put_fact('login is defined here', 'auth.py', digest)
        self.assertTrue(self.memory.facts()[0]['current'])
        source.write_text('def login(user): pass\n')
        self.assertFalse(self.memory.facts()[0]['current'])
        with self.assertRaises(ValueError):
            self.memory.put_fact('unsafe', '../outside', digest)
        personal = PersonalPreferences(Path(self.temp.name) / 'user')
        personal.add('Prefer concise answers')
        self.assertEqual(personal.list()[0]['text'], 'Prefer concise answers')
        self.assertFalse((self.root / '.codemind' / 'preferences.db').exists())

    def test_open_panel_context_is_isolated_bounded_and_source_checked(self):
        source = self.root / 'auth.py'
        source.write_text('def login(): pass\n')
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        repo = repository_id(self.root)
        first = ChatWindow.open(repo)
        second = ChatWindow.open(repo)
        ChatWindow.record(repo, first, question='Where is login?', answer='login is in auth.py',
                          redact=lambda value: value,
                          snapshot_id='a' * 32, sources=[{'path': 'auth.py', 'sourceHash': digest}],
                          target={'name': 'login', 'path': 'auth.py'})
        self.assertEqual(ChatWindow.context(repo, second, self.root)['status'], 'not_needed')
        self.assertEqual(ChatWindow.context(repo, first, self.root, 'a' * 32)['status'], 'used')
        self.assertEqual(ChatWindow.context(repo, first, self.root, 'b' * 32)['status'], 'stale')
        source.write_text('def login(user): pass\n')
        self.assertEqual(ChatWindow.context(repo, first, self.root, 'a' * 32)['status'], 'stale')
        ChatWindow.close(repo, first)
        self.assertEqual(ChatWindow.context(repo, first, self.root)['status'], 'unavailable')
        self.assertFalse((self.root / '.codemind' / 'conversation_memory.db').exists())


class FollowupBudgetTests(unittest.TestCase):
    def test_continuations_and_latest_topic_survive_long_history(self):
        from knowledge_base.conversation_memory import is_followup
        self.assertTrue(is_followup('And the return value?'))
        self.assertTrue(is_followup('What about exceptions?'))
        self.assertFalse(is_followup('Explain auth.py'))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'a.py'
            source.write_text('def a(): return 1\n')
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            sid = ChatWindow.open('budget-test')
            try:
                for i in range(12):
                    ChatWindow.record('budget-test', sid, question=f'TOPIC_{i} ' + 'q'*900,
                        answer='a'*500, redact=lambda x:x, snapshot_id='s',
                        sources=[{'path':'a.py','sourceHash':digest}], target={'name':'a','path':'a.py'})
                context = ChatWindow.context('budget-test', sid, root, 's')
                self.assertTrue(context['topics'].startswith('Question: TOPIC_11'))
                self.assertLessEqual(len(context['topics']),900)
                self.assertTrue(context['truncated'])
            finally:
                ChatWindow.close('budget-test',sid)
