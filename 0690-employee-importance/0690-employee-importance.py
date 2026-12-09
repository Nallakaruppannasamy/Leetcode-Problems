from typing import List

class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        emp_map = {emp.id: emp for emp in employees}

        def dfs(emp_id: int) -> int:
            emp = emp_map[emp_id]
            return emp.importance + sum(dfs(sub_id) for sub_id in emp.subordinates)

        return dfs(id)