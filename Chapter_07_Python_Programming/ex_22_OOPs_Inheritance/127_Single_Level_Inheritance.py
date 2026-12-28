class BaseTest:
    driver = "Chrome"

    def setUp(self):
        print("Base Test is setup is ready!")


class LoginTest(BaseTest):
    def run(self):
        self.setUp()
        print("Running TestCases...")


t = LoginTest()
t.run()
