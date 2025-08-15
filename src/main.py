import random


def MontyHall(switch: bool) -> bool:
    
    doors= ['car'] + ['goat'] *2
    random.shuffle(doors)
    initial_choice= random.choice(range(3))
    
    revealed_doors= [i for i in range(3) if i != initial_choice and doors[i] == 'goat']
    door_revealed= random.choice(revealed_doors)
    
    if switch:
        final_choice= [i for i in range(3) if i != initial_choice and i != door_revealed][0]
    else:
        final_choice= initial_choice
    
    return doors[final_choice] == 'car'




def simulate_montyhall(n: int= 1000):
    
    number_with_switching= sum(MontyHall(switch=True) for _ in range(n))
    number_without_switching=sum(MontyHall(False) for _ in range(n))
    
    return number_with_switching,number_without_switching


if __name__== '__main__':
    n= 1000000
    num_with_switching,num_without_switching= simulate_montyhall(n)
    print(f'the number of wininngs with switching is: {num_with_switching/n * 100}%')
    print(f'the number of wininngs without switching is: {num_without_switching/n * 100}%')
    print(f"Winning percentage without switching doors: {(num_without_switching/n):.2%}")
    print(f"Winning percentage with    switching doors: {(num_with_switching/n):.2%}")