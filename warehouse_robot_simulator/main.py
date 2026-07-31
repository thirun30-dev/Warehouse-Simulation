import pygame

from settings import *
from warehouse import Warehouse
from renderer import Renderer
from robot import Robot
from package import Package
from pathfinding import astar

pygame.init()

# ---------------------------------
# Window Setup
# ---------------------------------

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Warehouse Robot Simulator")

clock = pygame.time.Clock()

# ---------------------------------
# Create Objects
# ---------------------------------

warehouse = Warehouse()
renderer  = Renderer(screen)

robot   = Robot(row=0, col=0)
package = Package(warehouse)

delivery_zone = (18, 18)

# ---------------------------------
# Simulation State
# ---------------------------------

mission = 1
target  = (package.row, package.col)

robot.set_path(astar(warehouse, (robot.row, robot.col), target))
robot.state = "MOVING_TO_PACKAGE"

# ---------------------------------
# Main Loop
# ---------------------------------

running = True

while running:

    clock.tick(FPS)

    # -----------------------------
    # Events
    # -----------------------------

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -----------------------------
    # Robot Movement
    # -----------------------------

    if robot.path:
        pygame.time.delay(120)
        robot.move()

    # -----------------------------
    # Package Pickup
    # -----------------------------

    if (
        robot.state == "MOVING_TO_PACKAGE"
        and robot.row == package.row
        and robot.col == package.col
    ):
        robot.carrying = True
        robot.state    = "MOVING_TO_DELIVERY"
        package.picked = True

        target = delivery_zone
        robot.set_path(astar(warehouse, (robot.row, robot.col), target))

    # -----------------------------
    # Package Delivery
    # -----------------------------

    if (
        robot.state == "MOVING_TO_DELIVERY"
        and robot.row == delivery_zone[0]
        and robot.col == delivery_zone[1]
    ):
        robot.carrying = False
        robot.state    = "IDLE"

        print(f"Mission {mission} Completed!")
        mission += 1

        pygame.time.delay(800)

        package.spawn(warehouse)
        target = (package.row, package.col)
        robot.set_path(astar(warehouse, (robot.row, robot.col), target))
        robot.state = "MOVING_TO_PACKAGE"

    # -----------------------------
    # Drawing
    # -----------------------------

    screen.fill(DARK_BG)

    renderer.draw_grid(warehouse)
    renderer.draw_target(delivery_zone)
    renderer.draw_package(package)
    robot.draw(screen)

    renderer.draw_panel(robot, package, target, mission)

    pygame.display.flip()

pygame.quit()