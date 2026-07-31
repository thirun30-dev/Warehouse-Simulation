"""
main.py – Warehouse Robot Simulator  //  Phase 2: Fleet Management

Controls:
    ESC / window-close  →  quit
    SPACE               →  manually spawn a new task
"""

import pygame

from settings import *
from warehouse        import Warehouse
from renderer         import Renderer
from dashboard        import Dashboard
from robot_manager    import RobotManager
from task_manager     import TaskManager
from scheduler        import Scheduler
from collision_manager import CollisionManager
from analytics        import Analytics

# ──────────────────────────────────────────────────────────────────────
# Pygame bootstrap
# ──────────────────────────────────────────────────────────────────────

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Warehouse Robot Simulator  //  Fleet Management")
clock  = pygame.time.Clock()

# ──────────────────────────────────────────────────────────────────────
# System initialisation
# ──────────────────────────────────────────────────────────────────────

warehouse         = Warehouse()
renderer          = Renderer(screen)
dashboard         = Dashboard(screen)
robot_manager     = RobotManager()
task_manager      = TaskManager()
scheduler         = Scheduler()
collision_manager = CollisionManager()
analytics         = Analytics()

# Spawn fleet
robot_manager.spawn_robots(N_ROBOTS, warehouse, collision_manager)

# Seed initial tasks (one per robot so they're busy immediately)
for _ in range(N_ROBOTS):
    task_manager.generate_task(warehouse)

# ──────────────────────────────────────────────────────────────────────
# Simulation loop
# ──────────────────────────────────────────────────────────────────────

tick       = 0
running    = True
fps_actual = FPS

while running:

    # ── Timing ────────────────────────────────────────────────────────
    clock.tick(FPS)
    fps_actual = max(1, int(clock.get_fps()))

    # ── Event handling ─────────────────────────────────────────────────
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                task_manager.generate_task(warehouse)

    # ── Auto-spawn tasks ───────────────────────────────────────────────
    if tick > 0 and tick % TASK_SPAWN_INTERVAL == 0:
        task_manager.generate_task(warehouse)

    # ── Scheduler: assign idle robots to pending tasks ─────────────────
    idle_robots   = robot_manager.get_idle_robots()
    pending_tasks = task_manager.get_pending_tasks()
    assignments   = scheduler.assign_tasks(idle_robots, pending_tasks, warehouse)

    for robot, task in assignments:
        task_manager.assign_task(task, robot.robot_id)
        robot_manager.assign_task(robot, task, warehouse)

    # ── Simulation update ──────────────────────────────────────────────
    robot_manager.update_all(warehouse, collision_manager, task_manager)

    # ── Analytics ──────────────────────────────────────────────────────
    analytics.update(robot_manager.robots, task_manager, tick)

    # ── Render scene ───────────────────────────────────────────────────
    screen.fill(DARK_BG)

    renderer.draw_grid(warehouse)
    renderer.draw_delivery_zones()
    renderer.draw_tasks(task_manager)
    renderer.draw_paths(robot_manager.robots)
    renderer.draw_robots(robot_manager.robots)

    # ── Render dashboard panel ─────────────────────────────────────────
    dashboard.draw(robot_manager.robots, analytics, task_manager, fps_actual)

    pygame.display.flip()
    tick += 1

pygame.quit()