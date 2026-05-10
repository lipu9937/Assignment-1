from django.test.runner import DiscoverRunner


class CustomTestRunner(DiscoverRunner):
    """
    Custom Test Runner

    Shows:
    - Total tests
    - Passed count
    - Failed count
    """

    def run_suite(self, suite, **kwargs):
        result = super().run_suite(suite, **kwargs)

        total_tests = result.testsRun
        failures = len(result.failures)
        errors = len(result.errors)

        failed_tests = failures + errors
        passed_tests = total_tests - failed_tests

        print("\n==============================")
        print(" TEST SUMMARY ")
        print("==============================")
        print(f"Total Tests : {total_tests}")
        print(f"Passed      : {passed_tests}")
        print(f"Failed      : {failed_tests}")
        print("==============================\n")

        return result