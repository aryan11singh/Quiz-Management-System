import io
import sqlite3
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from quiz import play_quiz


class QuizLengthTest(unittest.TestCase):
    def test_question_count_respects_advertised_maximum(self):
        with sqlite3.connect(":memory:") as conn:
            conn.executescript("""
                CREATE TABLE questions (qno INTEGER, ques TEXT, a TEXT, b TEXT, c TEXT, d TEXT, correct TEXT, explanation TEXT);
                CREATE TABLE attempts (student_name TEXT, score INTEGER, total_questions INTEGER, score_percentage REAL, time_taken_seconds INTEGER, attempt_date TEXT, passed INTEGER);
                CREATE TABLE leaderboard (name TEXT, score INTEGER, total_questions INTEGER, scoreper REAL);
            """)
            conn.executemany(
                "INSERT INTO questions VALUES (?, ?, 'A', 'B', 'C', 'D', 'a', '')",
                [(i, f"Question {i}") for i in range(60)]
            )
            with patch("builtins.input", side_effect=["Tester", "999"] + ["a"] * 60):
                with redirect_stdout(io.StringIO()):
                    play_quiz(conn)
            total = conn.execute("SELECT total_questions FROM attempts").fetchone()[0]
            self.assertEqual(total, 50)
