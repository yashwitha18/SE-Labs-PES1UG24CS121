# Lava Escape Repair Lab

This project is a vertical platformer survival game using **Pygame**. It demonstrates jump physics, one-way platform collision, vertical camera tracking, rising hazards, and procedural level generation.

## Run the game

```bash
pip install -r requirements.txt
python main.py
```

Controls: **A/D** or **Left/Right** to move; **Space/W/Up** to jump; **R** to restart.

## Lab 4 changes

- Fixed one-way ledges so the player lands only while descending across a platform's top edge.
- Added shaking crumbling ledges that disappear shortly after landing.
- Added spring platforms that launch the player higher than a normal jump.
- Added a lava speed danger meter and recurring two-second surges every eight seconds.

## Submission checklist

The lab handout asks for a 10-second gameplay video before changes, a 10-second video after changes, the updated code, and the complete AI chat history exported as a document or PDF. Store those evidence files in this `Lab-4` folder before submission. No gameplay videos or chat export are included in this code change.
