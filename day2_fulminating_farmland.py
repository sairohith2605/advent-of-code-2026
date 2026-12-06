with open("inputs/day2.txt", "r", encoding="utf-8") as file:
    waypoints = file.read().strip()


waypoint_lookup_conf: dict[str, int] = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def calc_distance(waypoints_in: str):
    sum = last_pos = current_pos = 0
    for i in range(len(waypoints_in)):
        current_pos = waypoint_lookup_conf[waypoints_in[i]]
        if current_pos == last_pos:
            sum += 6
        else:
            sum += (
                current_pos - last_pos
                if current_pos > last_pos
                else (5 - last_pos) + current_pos + 1
            )
        last_pos = current_pos
    return sum


print(calc_distance(waypoints_in=waypoints)) #3457

waypoints_rearr = sorted(
    waypoints,
    reverse=True,
    key=lambda w: (999, "r") if w == "r" else (waypoint_lookup_conf.get(w), w),
)
print(calc_distance("".join(waypoints_rearr))) #5581
