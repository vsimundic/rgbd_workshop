"""Helper module that builds the list of spawn_entity nodes for random colored objects."""

import math
import os
import random

from launch_ros.actions import Node


_COLORS = [
    (0.95, 0.20, 0.20, 1.0),  # red
    (0.20, 0.45, 0.95, 1.0),  # blue
    (0.20, 0.80, 0.35, 1.0),  # green
    (0.95, 0.75, 0.15, 1.0),  # yellow
    (0.85, 0.30, 0.85, 1.0),  # purple
    (0.10, 0.80, 0.80, 1.0),  # cyan
    (0.95, 0.50, 0.20, 1.0),  # orange
    (0.55, 0.55, 0.55, 1.0),  # grey
]


def _box_sdf(model_name: str, rgba: tuple, size: float) -> str:
    r, g, b, a = rgba
    return f"""<?xml version="1.0"?>
<sdf version="1.6">
  <model name="{model_name}">
    <static>true</static>
    <link name="link">
      <pose>0 0 {size / 2.0:.3f} 0 0 0</pose>
      <collision name="collision">
        <geometry>
          <box>
            <size>{size:.3f} {size:.3f} {size:.3f}</size>
          </box>
        </geometry>
      </collision>
      <visual name="visual">
        <geometry>
          <box>
            <size>{size:.3f} {size:.3f} {size:.3f}</size>
          </box>
        </geometry>
        <material>
          <ambient>{r:.3f} {g:.3f} {b:.3f} {a:.3f}</ambient>
          <diffuse>{r:.3f} {g:.3f} {b:.3f} {a:.3f}</diffuse>
        </material>
      </visual>
    </link>
  </model>
</sdf>
"""


def _random_positions(
    count: int,
    min_radius: float = 1.0,
    max_radius: float = 3.0,
    min_separation: float = 0.4,
) -> list:
    positions = []
    max_attempts = 2000

    for _ in range(max_attempts):
        if len(positions) >= count:
            break

        theta = random.uniform(0.0, 2.0 * math.pi)
        radius = random.uniform(min_radius, max_radius)
        candidate = (radius * math.cos(theta), radius * math.sin(theta))

        if all(math.dist(candidate, existing) >= min_separation for existing in positions):
            positions.append(candidate)

    if len(positions) < count:
        raise RuntimeError("Could not place enough non-overlapping objects")

    return positions


def make_spawn_nodes(
    count: int = 10,
    size: float = 0.2,
    model_dir: str = "/tmp/rgbd_sim_objects",
    min_radius: float = 1.0,
    max_radius: float = 3.0,
) -> list:
    """Return a list of spawn_entity Nodes for `count` randomly placed colored boxes."""
    os.makedirs(model_dir, exist_ok=True)
    positions = _random_positions(count=count, min_radius=min_radius, max_radius=max_radius)
    nodes = []

    for index, (x, y) in enumerate(positions):
        model_name = f"random_box_{index}"
        model_path = os.path.join(model_dir, f"{model_name}.sdf")
        rgba = _COLORS[index % len(_COLORS)]

        with open(model_path, "w", encoding="utf-8") as f:
            f.write(_box_sdf(model_name=model_name, rgba=rgba, size=size))

        nodes.append(
            Node(
                package="gazebo_ros",
                executable="spawn_entity.py",
                output="screen",
                arguments=[
                    "-entity", model_name,
                    "-file", model_path,
                    "-x", f"{x:.3f}",
                    "-y", f"{y:.3f}",
                    "-z", "0.0",
                ],
            )
        )

    return nodes
