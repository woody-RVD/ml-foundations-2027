class LeetCodeLog:
    def __init__(self) -> None:
        self.solved_problems = []
    
    def add(self, no, title, level):
        self.solved_problems.append(Problem(no, title, level))
    
    def count(self):
        return len(self.solved_problems)
    
    def show(self, level):
        return [x for x in self.solved_problems if x.level == level]
    
    def save(self, file_name):
        with open(file_name, "w", encoding="utf-8") as f:
            for problem in self.solved_problems:
               f.write(f"{problem.no}. {problem.title} ({problem.level})\n")


class Problem:
    def __init__(self, no, title, level) -> None:
        self.no = no
        self.title = title
        self.level = level

if __name__ =="__main__":

    a = LeetCodeLog()
    a.add(1, "Two Sum", "Easy")
    a.add(977, "Squares of a Sorted Array", "Easy")
    a.add(167, "Two Sum II", "Medium")

    print(a.count())

    ez_problems = a.show("Easy")

    a.save("leetcode_log.txt")