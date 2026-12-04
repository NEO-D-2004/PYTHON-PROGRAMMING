class Zohocorp:
    emp = 50000

    def __init__(self, company):
        self.company = company

    def meth_zc(self):
        print(f"Company: {self.company}")
        print(f"Employees in Zohocorp: {Zohocorp.emp}")


class Department(Zohocorp):
    dept = "Design, Development, Deployment"

    def __init__(self, company, depts):
        super().__init__(company)
        self.depts = depts

    def meth_dept(self):
        super().meth_zc()
        print(f"Departments in Zohocorp: {Department.dept}")
        print(f"Selected Department: {self.depts}")


class Team(Department):
    teams = "team1, team2, team3"

    def __init__(self, company, depts, teams):
        super().__init__(company, depts)
        self.teams = teams

    def meth_t(self):
        super().meth_dept()
        print(f"Available Teams: {Team.teams}")
        print(f"Assigned Team: {self.teams}")


obj = Team("Zoho Corp", "Development", "team1")
obj.meth_t()

