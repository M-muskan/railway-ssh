def build_route():
    source = input("Source: ")
    destination = input("Destination: ")

    stops = []
    distances = []

    n = int(input("Number of Stops: "))
    prev = source

    for i in range(n):
        stop = input(f"Stop {i+1}: ")
        dist = int(input(f"Distance from {prev} to {stop} (KM): "))
        stops.append(stop)
        distances.append(dist)
        prev = stop

    last_dist = int(input(f"Distance from {prev} to {destination} (KM): "))
    distances.append(last_dist)

    route = source + " -> " + " -> ".join(stops) + " -> " + destination

    return route, source, destination, ",".join(stops), ",".join(map(str, distances))


def calculate_price(train, boarding, destination, coach):
    if not train.get('segment_distance'):
        stops = [train['source']] + train['stops'].split(",") + [train['destination']]
        clean = list(dict.fromkeys(stops))

        i1 = clean.index(boarding)
        i2 = clean.index(destination)

        segment = abs(i2 - i1)
        per_segment = train['total_distance'] / (len(clean)-1)

        distance = segment * per_segment
        return int(distance * train[f'per_km_{coach}'])

    stations = [train['source']] + train['stops'].split(",") + [train['destination']]
    distances = list(map(int, train['segment_distance'].split(",")))
    clean = list(dict.fromkeys(stations))

    i1 = clean.index(boarding)
    i2 = clean.index(destination)

    if i1 > i2:
        i1, i2 = i2, i1

    total_dist = sum(distances[i1:i2])
    return int(total_dist * train[f'per_km_{coach}'])