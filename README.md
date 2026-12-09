College Campus Shortest Path Finder
Project Overview
College Campus Shortest Path Finder is a Python project that finds the
shortest route between two locations on a college campus using
Dijkstra's shortest-path algorithm.

The campus is represented as a weighted graph. Each location is a
vertex, each connection between locations is an edge, and the edge
weight represents the estimated distance between the two locations.
Features
- Finds the shortest path between a source and a destination.
- Calculates the total distance of the selected path.
- Uses an adjacency list to represent the campus map.
- Uses a priority queue through Python's heapq module.
- Accepts location names without requiring exact capitalization.
Campus Locations
The graph includes the following locations:
1. College gate 1
2. College main building
3. College gate 2
4. H hostel
5. Ratan devi hostel
6. Central mess Hall
7. Tej Hostel
8. library
9. Mechanical Workshop
10. Auditorium
11. Canteen
12. Playground
13. Pharmacy Building
14. Ott
15. Acerc building
16. Boys hostel
17. College gate 3
Technologies Used
- Python
- heapq module
- Dijkstra's shortest-path algorithm
- Graph data structure (adjacency list)
Algorithm
Dijkstra's algorithm is used to calculate the shortest distance from the
source location to the destination location.

The program maintains the shortest known distance to each location and
uses a priority queue to process the location with the smallest current
distance first. It also stores the previous location so that the final
route can be reconstructed.
