import heapq
adj_list={
    "College gate 1":[("College main building",20),("College gate 2",150),("H hostel",145),("Ratan devi hostel",120),("Central mess Hall",140),("Tej Hostel",145),("library",140),("Mechanical Workshop",145),("Auditorium",150),("Canteen",170),("Playground",165),("Pharmacy Building",175),("Ott",190),("Acerc building",180),("Boys hostel",190),("College gate 3",220)],
    "College main building":[("College gate 1",20),("College gate 2",120),("H hostel",100),("Ratan devi hostel",80),("Central mess Hall",100),("Tej Hostel",105),("library",80),("Mechanical Workshop",95),("Auditorium",100),("Canteen",130),("Playground",125),("Pharmacy Building",135),("Ott",150),("Acerc building",140),("Boys hostel",150),("College gate 3",180)],
    "College gate 2":[("College gate 1",150),("College main building",120),("H hostel",20),("Ratan devi hostel",120),("Central mess Hall",140),("Tej Hostel",145),("library",90),("Mechanical Workshop",145),("Auditorium",150),("Canteen",50),("Playground",55),("Pharmacy Building",60),("Ott",80),("Acerc building",70),("Boys hostel",140),("College gate 3",170)],
    "H hostel":[("College gate 1",145),("College main building",100),("College gate 2",20),("Ratan devi hostel",100),("Central mess Hall",120),("Tej Hostel",125),("library",70),("Mechanical Workshop",125),("Auditorium",130),("Canteen",30),("Playground",35),("Pharmacy Building",40),("Ott",80),("Acerc building",70),("Boys hostel",120),("College gate 3",150)],
    "Ratan devi hostel":[("College gate 1",120),("College main building",80),("College gate 2",120),("H hostel",100),("Central mess Hall",90),("Tej Hostel",95),("library",85),("Mechanical Workshop",100),("Auditorium",110),("Canteen",130),("Playground",125),("Pharmacy Building",140),("Ott",150),("Acerc building",140),("Boys hostel",100),("College gate 3",160)],
    "Central mess Hall":[("College gate 1",140),("College main building",100),("College gate 2",140),("H hostel",120),("Ratan devi hostel",90),("Tej Hostel",110),("library",100),("Mechanical Workshop",110),("Auditorium",80),("Canteen",60),("Playground",75),("Pharmacy Building",90),("Ott",120),("Acerc building",110),("Boys hostel",100),("College gate 3",180)],
    "Tej Hostel":[("College gate 1",145),("College main building",105),("College gate 2",145),("H hostel",125),("Ratan devi hostel",95),("Central mess Hall",110),("library",100),("Mechanical Workshop",80),("Auditorium",100),("Canteen",120),("Playground",110),("Pharmacy Building",130),("Ott",140),("Acerc building",130),("Boys hostel",90),("College gate 3",170)],
    "library":[("College gate 1",140),("College main building",80),("College gate 2",90),("H hostel",70),("Ratan devi hostel",85),("Central mess Hall",100),("Tej Hostel",100),("Mechanical Workshop",45),("Auditorium",60),("Canteen",90),("Playground",100),("Pharmacy Building",110),("Ott",120),("Acerc building",100),("Boys hostel",120),("College gate 3",150)],
    "Mechanical Workshop":[("College gate 1",145),("College main building",95),("College gate 2",145),("H hostel",125),("Ratan devi hostel",100),("Central mess Hall",110),("Tej Hostel",80),("library",45),("Auditorium",70),("Canteen",110),("Playground",90),("Pharmacy Building",100),("Ott",130),("Acerc building",90),("Boys hostel",110),("College gate 3",160)],
    "Auditorium":[("College gate 1",150),("College main building",100),("College gate 2",150),("H hostel",130),("Ratan devi hostel",110),("Central mess Hall",80),("Tej Hostel",100),("library",60),("Mechanical Workshop",70),("Canteen",70),("Playground",85),("Pharmacy Building",90),("Ott",110),("Acerc building",100),("Boys hostel",130),("College gate 3",170)],
    "Canteen":[("College gate 1",170),("College main building",130),("College gate 2",50),("H hostel",30),("Ratan devi hostel",130),("Central mess Hall",60),("Tej Hostel",120),("library",90),("Mechanical Workshop",110),("Auditorium",70),("Playground",25),("Pharmacy Building",50),("Ott",90),("Acerc building",80),("Boys hostel",110),("College gate 3",140)],
    "Playground":[("College gate 1",165),("College main building",125),("College gate 2",55),("H hostel",35),("Ratan devi hostel",125),("Central mess Hall",75),("Tej Hostel",110),("library",100),("Mechanical Workshop",90),("Auditorium",85),("Canteen",25),("Pharmacy Building",30),("Ott",70),("Acerc building",65),("Boys hostel",100),("College gate 3",130)],
    "Pharmacy Building":[("College gate 1",175),("College main building",135),("College gate 2",60),("H hostel",40),("Ratan devi hostel",140),("Central mess Hall",90),("Tej Hostel",130),("library",110),("Mechanical Workshop",100),("Auditorium",90),("Canteen",50),("Playground",30),("Ott",60),("Acerc building",45),("Boys hostel",120),("College gate 3",145)],
    "Ott":[("College gate 1",190),("College main building",150),("College gate 2",80),("H hostel",80),("Ratan devi hostel",150),("Central mess Hall",120),("Tej Hostel",140),("library",120),("Mechanical Workshop",130),("Auditorium",110),("Canteen",90),("Playground",70),("Pharmacy Building",60),("Acerc building",40),("Boys hostel",100),("College gate 3",120)],
    "Acerc building":[("College gate 1",180),("College main building",140),("College gate 2",70),("H hostel",70),("Ratan devi hostel",140),("Central mess Hall",110),("Tej Hostel",130),("library",100),("Mechanical Workshop",90),("Auditorium",100),("Canteen",80),("Playground",65),("Pharmacy Building",45),("Ott",40),("Boys hostel",90),("College gate 3",110)],
    "Boys hostel":[("College gate 1",190),("College main building",150),("College gate 2",140),("H hostel",120),("Ratan devi hostel",100),("Central mess Hall",100),("Tej Hostel",90),("library",120),("Mechanical Workshop",110),("Auditorium",130),("Canteen",110),("Playground",100),("Pharmacy Building",120),("Ott",100),("Acerc building",90),("College gate 3",80)],
    "College gate 3":[("College gate 1",220),("College main building",180),("College gate 2",170),("H hostel",150),("Ratan devi hostel",160),("Central mess Hall",180),("Tej Hostel",170),("library",150),("Mechanical Workshop",160),("Auditorium",170),("Canteen",140),("Playground",130),("Pharmacy Building",145),("Ott",120),("Acerc building",110),("Boys hostel",80)]
}
def dijkstra(adj_list,source,destination):
    distances={node: float('inf') for node in adj_list}
    distances[source]=0

    previous={}
    pq = [(0, source)]
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        if current_node==destination:
            break
        for neighbour, weight in adj_list[current_node]:
            distance = current_distance + weight

            if distance < distances[neighbour]:
                distances[neighbour] = distance
                previous[neighbour] = current_node

                heapq.heappush(pq, (distance, neighbour))
    if distances[destination]==float('inf'):
        return None, None
    path=[]
    current=destination

    while current != source:
        path.append(current)
        current = previous[current]

    path.append(source)
    path.reverse()

    return distances[destination],path


print("\n===== COLLEGE CAMPUS NAVIGATION SYSTEM =====")

print("\nAvailable Locations:")
for location in adj_list:
    print("-", location)


location_dict = {
    location.strip().casefold(): location
    for location in adj_list
}

source_input = input("\nEnter Source Location: ").strip()
destination_input = input("Enter Destination Location: ").strip()

source = location_dict.get(source_input.casefold())
destination = location_dict.get(destination_input.casefold())


if source is None:
    print("\nInvalid Source Location!")

elif destination is None:
    print("\nInvalid Destination Location!")

else:
    distance, path = dijkstra(adj_list, source, destination)

    if path is None:
        print("\nNo Path Available!")

    else:
        print("\n ----Shortest Path Result----")

        print("\nSource:", source)
        print("Destination:", destination)

        print("\nShortest Distance:", distance, "meters")

        print("\nShortest Path:")
        print(" -> ".join(path))