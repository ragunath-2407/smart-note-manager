import unittest
import os
import json
from app import app, init_db

class QuickNoteColourfulTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DB_NAME'] = 'test_notes_colourful.db'
        self.app = app.test_client()
        init_db()

    def tearDown(self):
        app.config['DB_NAME'] = 'notes.db'
        if os.path.exists('test_notes_colourful.db'):
            os.remove('test_notes_colourful.db')

    def test_create_colourful_note(self):
        response = self.app.post('/notes', json={
            'title': 'My Pastel Note',
            'text': '<b>Bold</b> content',
            'color': 'yellow',
            'category': 'Ideas',
            'tags': 'creative',
            'is_pinned': True,
            'is_favorite': True
        })
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['title'], 'My Pastel Note')
        self.assertEqual(data['color'], 'yellow')
        self.assertTrue(data['is_favorite'])

        res_get = self.app.get('/notes')
        notes = res_get.get_json()
        self.assertEqual(len(notes), 1)
        self.assertEqual(notes[0]['color'], 'yellow')

    def test_toggle_favorite(self):
        res_post = self.app.post('/notes', json={'text': 'Fav test', 'is_favorite': False})
        note_id = res_post.get_json()['id']

        res_fav = self.app.patch(f'/notes/{note_id}/favorite')
        self.assertEqual(res_fav.status_code, 200)
        self.assertTrue(res_fav.get_json()['is_favorite'])

if __name__ == '__main__':
    unittest.main()
