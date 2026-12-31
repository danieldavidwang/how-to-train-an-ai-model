"""Run one stage or the full exercise. Only unfinished stubs count as pending."""

import argparse
import sys
import unittest

from .test_tokenizer import DecodeTests, MergeTests, EncodeTests, TrainTests

STAGES = {"decode": DecodeTests, "merge": MergeTests, "encode": EncodeTests, "train": TrainTests}


class ExerciseResult(unittest.TestResult):
    def addError(self, test, error):
        if error[0] is NotImplementedError:
            self.addSkip(test, str(error[1]))
        else:
            super().addError(test, error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES, nargs="?")
    parser.add_argument("--check-starter", action="store_true",
                        help="Check a fresh starter without claiming the exercise is solved.")
    args = parser.parse_args()
    if args.check_starter and args.stage:
        parser.error("Use --check-starter by itself.")

    pending = False
    for name, case in STAGES.items():
        if args.stage and name != args.stage:
            continue
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(case)
        result = ExerciseResult()
        suite.run(result)
        if not result.testsRun:
            sys.exit(f"No checks found for {name}().")
        if not result.wasSuccessful():
            for test, traceback in result.failures + result.errors:
                print(test, traceback, sep="\n", file=sys.stderr)
            sys.exit(f"Check your work in {name}().")
        if result.skipped:
            pending = True
            print(f"TODO  {name}() — {result.skipped[0][1]}")
        else:
            print(f"PASS  {name}() — {result.testsRun} checks")
        if args.check_starter and len(result.skipped) != result.testsRun:
            sys.exit("Expected an untouched starter. Use python3 -m tests to check your work.")
    if args.check_starter:
        print("Starter ready. All four stages are intentionally unfinished.")
    elif pending:
        print("Keep going. A TODO is an unfinished function.")
        sys.exit(2)
    else:
        print("All requested checks passed.")


if __name__ == "__main__":
    main()
