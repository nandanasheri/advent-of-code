import heapq

INPUT = "yggvgoyggrgovrgvvogyyvvryyggygvgvvogovyovoggrrvvrovgyvyovyooggyvrgvgvrggggvrrvoggvoyogvvgvygyvgvvgyvyrgggrvggovrgvogrvrovgroorgovgggyyvoygrovyroygogogryvvgrvrroyvovyoyvvovyyogyyogvgvogvvgvgyrgvooyryrgovyvygyyrrvvvyoygyoyovyvgoryyrggvyooovgyvyoggvovyyvgororrrygorgyogggvryyryvgoorgvoyryyovgyvygogogvyvrvygrryogryoyggggryrgroorvvgrygovyvyyvgrrygvorgvooygygovrvvyoggvrgryvvvgvvgvgrgrvoygogvvvyvgvrrygvovvyyvgggvvorgoogvgyggyvvrovygyyorgvgvyoyvyvrorgryyvvogygggovggovvvggyoggvvgvgvgvvoovvovryvvvovgovgrvgooyovgoggyogvrgvgrygyyooorgogoovvyovvvoygvygygoygovgoyogvgogygovgvyggvgvgooyrrvgvggrvvgyyyyygrggvovrvgoryooyrggovvgvoogrygygorvrrrgovvyvvvogygyvygrgrgoyrvgvvrygyyogvrrgoyryrvrvyoyggyrgggyvgorvgyoggvoyvrvvorygovvygovvovvogyovvrvyogvyyrogyvvggvvygooyvggvgvvyvgoovvoggvgrvrgoyoyyovyvyoyoyvyggorvogyogyvyyyyyoygvrgggyrvgvgovyrvgogoorovgvvvgvryovgyvyvyoryoyggogorygvyrgooyvvgryyyrvyvvrgvgoorggvvgrvvgovoyvgyogvoggovoovgvgygvrvovyyovogoyvrvvgoyyovgvygvogyvvvgyyvrrrgryoyvogvvgyovovygvgggvyrggrvvvovrrorvvrgovvoorygvvvrggvgrvrgogooryooggogvoyvy"
WAYPOINTS = "roygbv"


def solution():
    num = len(INPUT) * len(WAYPOINTS)
    full_waypoints = WAYPOINTS * num
    freq = {}
    for i in INPUT:
        if i not in freq:
            freq[i] = 1
        else:
            freq[i] += 1

    distance = 0
    i = 0
    prev_dist = 0
    curr_dist = 0

    while i < len(INPUT):
        max_distance = 0
        max_mark = ""
        
        for f in freq:
            mark = f
            dist = full_waypoints.find(mark, prev_dist + 1)
            # print(f"dist for f is {dist}, {f}, {prev_dist}")
            curr_dist = (dist - prev_dist)

            if curr_dist > max_distance:
                max_distance = curr_dist
                max_mark = f
                offset = dist
        
        # print(f"Max Mark {max_mark} Max Distance {max_distance}")
        if freq[max_mark] == 1:
            freq.pop(max_mark)
        else:
            freq[max_mark] -= 1
        
        if prev_dist != 0:
            distance += max_distance
        else:
            distance = max_distance
        # print(f"Mark {mark}, dist {dist}, prev {prev_dist}, distance {distance}")
        prev_dist = offset
        i += 1
    
    print(f"result {distance}")
    return distance


solution()
