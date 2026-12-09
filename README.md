# Among Us Pathfinding

This research project uses breadth-first search (BFS) to compare the shortest routes between 14 rooms on The Skeld. The Crewmate graph contains walking connections. The Imposter graph adds vent connections. Each graph edge counts as one transition.

## Run the analysis

From the repository folder, run the script with Python 3. The analysis uses the Python standard library.

```bash
python3 pathfinding.py
```

[`pathfinding.py`](pathfinding.py) defines both graphs, runs BFS, prints summary statistics, and regenerates [`pathfinding_results.csv`](pathfinding_results.csv) in the current folder. The CSV records the distances and Vent Advantage for all 91 unordered room pairs.

## Results

**Vent Advantage** is the Crewmate distance minus the Imposter distance. The percentage is the number of transitions saved divided by the Crewmate distance, multiplied by 100.

| Transitions saved | Room pairs |
| ---: | ---: |
| 0 | 71 |
| 1 | 17 |
| 2 | 3 |

The largest saving is two transitions. Navigation → Admin, O2 → Admin, and Electrical → MedBay each drop from three transitions to one.

## Planned Streamlit visualizer

- Add start and destination selectors using the 14 room names in `rooms`. Use the existing `bfs(graph, start)` on each graph and reconstruct one shortest route from its parent map.
- Display both routes, their distances, and Vent Advantage in transitions and percent. For the same room, show zero transitions and use N/A for the percentage.
- Draw both graphs with matching room positions, highlight the selected routes, and distinguish vents from walking connections. Use NetworkX and Matplotlib only for drawing.
- Guard the batch analysis and CSV export with `if __name__ == "__main__":` before importing the module into Streamlit. Verify that running the script directly still reproduces the saved CSV.
- Add `app.py` and a `requirements.txt` for Streamlit, NetworkX, and Matplotlib. Verify Navigation → Admin gives 3 versus 1 (66.67% saved), and Cafeteria → Weapons gives 1 versus 1 (0% saved).
