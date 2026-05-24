n = int(input())
z = ["Rat","Ox", "Tiger" ,"Rabbit", "Dragon" ,"Snake" ,"Horse", "Goat" ,"Monkey",
     "Rooster" ,"Dog", "Pig"
]

for _ in range(n):
    print("enter a number")
    year = int(input())
   
    index = (year - 2020) % 12
    print(z[index])