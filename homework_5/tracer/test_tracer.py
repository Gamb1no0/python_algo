import io
import unittest
from contextlib import redirect_stdout

from homework_5.tracer import tracer


class TracerTests(unittest.TestCase):
    def test_recursive_calls_and_returns(self):
        @tracer
        def factorial(n):
            return 1 if n == 0 else n * factorial(n - 1)

        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(factorial(2), 2)
        self.assertEqual(output.getvalue().splitlines(), [
            "-> factorial(2)",
            "  -> factorial(1)",
            "    -> factorial(0)",
            "    <- factorial(0) = 1",
            "  <- factorial(1) = 1",
            "<- factorial(2) = 2",
        ])

    def test_branching_recursion(self):
        @tracer
        def fib(n):
            return n if n < 2 else fib(n - 1) + fib(n - 2)

        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(fib(3), 2)
        self.assertEqual(output.getvalue().splitlines(), [
            "-> fib(3)", "  -> fib(2)", "    -> fib(1)",
            "    <- fib(1) = 1", "    -> fib(0)", "    <- fib(0) = 0",
            "  <- fib(2) = 1", "  -> fib(1)", "  <- fib(1) = 1",
            "<- fib(3) = 2",
        ])

    def test_positional_and_keyword_arguments(self):
        @tracer
        def add(a, *, b):
            return a + b

        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(add(2, b=3), 5)
        self.assertEqual(output.getvalue(), "-> add(2, b=3)\n<- add(2, b=3) = 5\n")

    def test_no_arguments_and_none_return(self):
        @tracer()
        def nothing():
            return None

        output = io.StringIO()
        with redirect_stdout(output):
            self.assertIsNone(nothing())
        self.assertEqual(output.getvalue(), "-> nothing()\n<- nothing() = None\n")

    def test_metadata_is_preserved(self):
        def original(n: int) -> int:
            """Описание исходной функции."""
            return n

        wrapped = tracer(original)
        self.assertEqual(wrapped.__name__, original.__name__)
        self.assertEqual(wrapped.__doc__, original.__doc__)
        self.assertEqual(wrapped.__annotations__, original.__annotations__)
        self.assertIs(wrapped.__wrapped__, original)

    def test_result_is_not_copied(self):
        value = [1, 2]

        @tracer
        def get_value():
            return value

        with redirect_stdout(io.StringIO()):
            self.assertIs(get_value(), value)

    def test_disabled_tracer(self):
        def original(n):
            return n * 2

        wrapped = tracer(enabled=False)(original)
        self.assertIs(wrapped, original)
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(wrapped(7), 14)
        self.assertEqual(output.getvalue(), "")

    def test_separate_calls_start_at_zero_depth(self):
        @tracer
        def identity(value):
            return value

        output = io.StringIO()
        with redirect_stdout(output):
            identity(1)
            identity(2)
        self.assertTrue(all(not line.startswith(" ") for line in output.getvalue().splitlines()))

    def test_mutual_recursion_shares_depth(self):
        @tracer
        def even(n):
            return True if n == 0 else odd(n - 1)

        @tracer
        def odd(n):
            return False if n == 0 else even(n - 1)

        output = io.StringIO()
        with redirect_stdout(output):
            self.assertTrue(even(2))
        self.assertEqual(output.getvalue().splitlines(), [
            "-> even(2)", "  -> odd(1)", "    -> even(0)",
            "    <- even(0) = True", "  <- odd(1) = True", "<- even(2) = True",
        ])

    def test_exception_propagates_and_depth_recovers(self):
        problem = ValueError("failure")

        @tracer
        def descend(n):
            if n == 0:
                raise problem
            return descend(n - 1)

        @tracer
        def ok():
            return 7

        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(ValueError) as caught:
                descend(1)
            self.assertEqual(ok(), 7)
        self.assertIs(caught.exception, problem)
        self.assertEqual(output.getvalue().splitlines(), [
            "-> descend(1)", "  -> descend(0)",
            "  !! descend(0) raised ValueError: failure",
            "!! descend(1) raised ValueError: failure",
            "-> ok()", "<- ok() = 7",
        ])

    def test_base_exception_does_not_leave_depth(self):
        @tracer
        def stop():
            raise SystemExit(2)

        output = io.StringIO()
        with redirect_stdout(output):
            for _ in range(2):
                with self.assertRaises(SystemExit):
                    stop()
        self.assertEqual(output.getvalue().splitlines()[2], "-> stop()")

    def test_mutable_arguments_are_shown_as_at_entry(self):
        @tracer
        def clear(values):
            values.clear()
            return 0

        values = [1, 2]
        output = io.StringIO()
        with redirect_stdout(output):
            clear(values)
        self.assertEqual(values, [])
        self.assertEqual(output.getvalue(), "-> clear([1, 2])\n<- clear([1, 2]) = 0\n")


if __name__ == "__main__":
    unittest.main()
