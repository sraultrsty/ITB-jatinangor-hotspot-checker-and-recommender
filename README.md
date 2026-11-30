# ITB Jatinangor Hotspot Checker & Recommender

A Python Command-Line Interface diagnostic and alternative Access Point (AP) recommender for **ITB Jatinangor** across four buildings: **Gedung Utama**, **KOICA**, **GKU3**, and **GKU1**.

## Group 11
- Keizha Azhfary Hasyim (13226041)
- Ridhwan Salim Ahmadi (13526045)
- Sritrusta Aulia Rizqi Ghashiya (13526049)
- Rizqi Radhitya Rachman (13526053)

## Repository Structure

- `main_program.py` — Core hotspot diagnostic and AP recommendation program.
- `demonstration.py` — Classroom demonstration version preloaded with dummy datasets for **three scenarios** so each failure case and recommended building can be tested easily.

## How the Program Works

The system evaluates a user's current hotspot experience across three checks and recommends an alternative building when an issue is detected:

1. **Signal Quality (`subprogram_01`)**
   - Calculates `effective_range` from a `100` m baseline range multiplied by an obstacle range factor (`1` = no obstacle, `2` = window, `3` = wooden wall, `4` = interior wall, `5` = other obstacle).
   - Computes `signal_percentage` based on distance from the AP and classifies quality as **Excellent**, **Good**, **Fair**, or **Poor**.

2. **Bandwidth Status (`subprogram_02`)**
   - Uses building bandwidth (`Mbps`) and active user count to compute throughput per user (`speed_per_user`).
   - Classifies status as **Normal** (`>= 10.0` Mbps/user) or **Congested** (`< 10.0` Mbps/user).

3. **Voltage Stability (`subprogram_03`)**
   - Inspects voltage readings for the current building and checks whether all readings stay at or above `10.0` V (`True` = stable, `False` = unstable).

4. **Alternative AP Recommender (`subprogram_04`)**
   - Checks other buildings in order and recommends the first alternative AP with both stable voltage and normal bandwidth.

## Data Structures

This project uses standard **Python lists** (parallel arrays, 2D lists, and 3D lists) to store building names, bandwidths, user counts, and voltage logs across scenarios.

## Running the Project

Run either script from your terminal or code editor:

```bash
python main_program.py
