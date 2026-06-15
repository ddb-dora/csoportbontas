import random

class Member:
    def __init__(self, id = -1, name = "No Name", sex = "b", age = 0):
        self.id = id
        self.name = name
        self.sex = sex
        self.age = age
    
    def __repr__(self):
        return f"ID: {self.id:3}, név: {self.name:30}, neme: {self.sex:2}, kor: {self.age:3}"
    

def data_read(filename_of_csv, data):
    with open(filename_of_csv, "r", encoding="utf-8") as f:
        first_line = f.readline()
        for line in f:
            id, name, sex, age = line.split(";")
            id = int(id)
            age = int(age)
            data.append(Member(id, name, sex, age))
            
# 
def group_maker(members, rounds = 15, group_size = 4):
    groups = {0: []}
    
    # 1 perfect distrbution of people based on age and gender
    women = [m for m in members if m.sex == 'n']
    men = [m for m in members if m.sex == 'f']
    
    women.sort(key=lambda m: m.age)
    men.sort(key=lambda m: m.age)

    # let's put them into the same list again
    sorted_members = []
    while women and men:
        sorted_members.append(women.pop(0))
        sorted_members.append(men.pop(0))

    # let's add if there were more from any of them
    sorted_members.extend(women)
    sorted_members.extend(men)    
    
    # separating them into groups of fours
    num_of_groups = 0
    while len(sorted_members) > 3:
        group = []
        for i in range(4):
            group.append(sorted_members.pop(0))
        groups[0].append(group)
        num_of_groups += 1
    if len(sorted_members) > 0: 
        groups[0].append(sorted_members)
    
    
    # Now let's make 15 of them by moving people around
    num_of_groups -= 1
    for i in range(1, rounds):
        groups[i] = []
        #num_of_groups = (groups[i - 1]).count()
        for j in range(num_of_groups):
            new_group = []
            if j == 0:
                new_group.append(groups[i-1][-1][0])
                new_group.append(groups[i-1][-2][1])
                new_group.append(groups[i-1][-3][2])
                
            elif j == 1:
                new_group.append(groups[i-1][j - 1][0])
                new_group.append(groups[i-1][-1][1])
                new_group.append(groups[i-1][-2][2])
            
            elif j == 2:
                new_group.append(groups[i-1][j - 1][0])
                new_group.append(groups[i-1][j - 2][1])
                new_group.append(groups[i-1][-1][2])
            else:
                new_group.append(groups[i-1][j - 1][0])
                new_group.append(groups[i-1][j - 2][1])
                new_group.append(groups[i-1][j - 3][2])
                
            new_group.append(groups[i-1][j][3])                     # Remains the same
            groups[i].append(new_group)



    
    return groups
    
def print_groups(groups, round = 15):
    j = 0
    for j in range(round):
        i = 0
        for group in groups[j]:
            print(i, " of ", j)
            for member in group:
                print(member)
            i += 1
    
# Checking if the groups were unique with no repeated pairings
from itertools import combinations
def is_unique(groups):
    counter = 0
    pairing_history = set()
    for round in groups:
        for group in groups[round]:
            
            for a, b in combinations(group, 2):
                pair = tuple(sorted((a.id, b.id)))
            
                if pair in pairing_history: 
                    print(pair)
                    counter += 1
                pairing_history.add(pair)
    print(counter, "ismétlődés volt")
    #return True
            
        
        
        

def main():
    emberek = []
    data_read("resztvevok.csv", emberek)
    
    # for i in range(len(emberek)):
    #     print(emberek[i])
        
    groups = group_maker(emberek, 15)
    print_groups(groups, 15)
    print(is_unique(groups))        # True means no 2 people ever got into the same group
                                    # False means some did
    
main()
        