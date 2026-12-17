"""Jaipur weekend planner."""
SIGHTS=[("Amber Fort",1,"8:00 AM",100,3),("Jal Mahal (viewpoint)",1,"11:30 AM",0,0.5),
("Hawa Mahal",1,"4:00 PM",50,1),("Johari Bazaar",1,"5:30 PM",0,2),
("City Palace",2,"9:30 AM",300,2.5),("Jantar Mantar",2,"12:30 PM",50,1),
("Albert Hall Museum",2,"3:00 PM",40,1.5),("Nahargarh sunset",2,"5:30 PM",50,2)]
def budget(tier="comfort"):
    entry=sum(s[3] for s in SIGHTS)
    food={"backpacker":700,"comfort":1600}[tier]*2
    stay={"backpacker":800,"comfort":2800}[tier]
    transport={"backpacker":600,"comfort":1800}[tier]
    return entry,food,stay,transport
def main():
    for day in (1,2):
        print(f"\nDay {day}:")
        for name,d,time,fee,hrs in SIGHTS:
            if d==day: print(f"  {time:<9} {name:<24} Rs.{fee}  ({hrs}h)")
    for tier in ("backpacker","comfort"):
        e,f,s,t=budget(tier)
        print(f"\n{tier.title()}: entry Rs.{e} + food Rs.{f} + stay Rs.{s} + transport Rs.{t} = Rs.{e+f+s+t}")
    print("\nTip: composite ticket covers several monuments - check at Amber Fort.")
if __name__=="__main__": main()
