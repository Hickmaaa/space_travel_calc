import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import matplotlib.image as image
import numpy as np
import random

'''
Visualizer of rockets under Newtonian physics.
Credits for much of this go to ChatGPT.
Earth image is CC0 from Wikimedia.
Note:  don't use the actual number of seconds -- you'll be here for a very long time
'''

def rocket_dual_animation(time1, accel1, time2, accel2, width=14, height=6):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_facecolor("black")
    ax.axis("off")

    # --- Earth image ---
    earth_img = image.imread('earth-icon.png')
    imagebox = OffsetImage(earth_img, zoom=0.15)
    ab_earth = AnnotationBbox(imagebox, (1, height/2), frameon=False)
    ax.add_artist(ab_earth)

    # --- Compute distances from acceleration and time ---
    dist1 = 0.5 * accel1 * time1**2
    dist2 = 0.5 * accel2 * time2**2
    max_distance = max(dist1, dist2)
    scale_factor = (width - 3) / max_distance  # scale to figure width
    dist1 *= scale_factor
    dist2 *= scale_factor

    # --- Planets at final rocket positions ---
    planet1 = patches.Circle((1 + dist1, height*0.65), 0.5, color="orange", ec="yellow")
    planet2 = patches.Circle((1 + dist2, height*0.35), 0.5, color="purple", ec="pink")
    ax.add_patch(planet1)
    ax.add_patch(planet2)

    # --- Rockets ---
    def create_rocket(y):
        body = patches.Rectangle((0, y-0.2), 1.5, 0.4, color="lightgrey")
        nose = patches.Polygon([[1.5, y-0.2],[2.0, y],[1.5, y+0.2]], closed=True, color="red")
        left_fin = patches.Polygon([[0.5, y-0.2],[0.5, y-0.35],[0.8, y-0.2]], closed=True, color="blue")
        right_fin = patches.Polygon([[0.5, y+0.2],[0.5, y+0.35],[0.8, y+0.2]], closed=True, color="blue")
        return [body, nose, left_fin, right_fin]

    rocket1_y = height*0.65
    rocket2_y = height*0.35
    rocket1 = create_rocket(rocket1_y)
    rocket2 = create_rocket(rocket2_y)
    for part in rocket1 + rocket2:
        ax.add_patch(part)

    # --- Rocket labels ---
    label1 = ax.text(0.75, rocket1_y, "1", color="green", fontsize=14, fontweight="bold", ha="center", va="center")
    label2 = ax.text(0.75, rocket2_y, "2", color="green", fontsize=14, fontweight="bold", ha="center", va="center")

    # --- Flames for both rockets ---
    def create_flames(y):
        flames = []
        flame_count = 6
        for _ in range(flame_count):
            f = patches.Polygon([[0, y],[ -0.2, y],[0, y]], closed=True, color=random.choice(["orange","yellow","red"]))
            flames.append(f)
            ax.add_patch(f)
            for i, alpha in zip([0.25,0.5,0.75],[0.2,0.1,0.05]):
                glow = patches.Polygon([[0, y],[-0.2*(1+i), y],[0, y]], closed=True,
                                       color=random.choice(["orange","yellow","red"]), alpha=alpha)
                flames.append(glow)
                ax.add_patch(glow)
        return flames

    flames1 = create_flames(rocket1_y)
    flames2 = create_flames(rocket2_y)

    # --- Stars ---
    star_count = 50
    stars_x = [random.uniform(0,width) for _ in range(star_count)]
    stars_y = [random.uniform(0,height) for _ in range(star_count)]
    star_scatter = ax.scatter(stars_x, stars_y, color="white", s=8)

    # --- Animation ---
    max_time = max(time1, time2)
    frames_per_second = 20
    total_frames = int(max_time * frames_per_second)

    def update(frame):
        t = frame / frames_per_second

        # Rocket positions
        x1 = 0.5 * accel1 * t**2 * scale_factor if t <= time1 else dist1
        x2 = 0.5 * accel2 * t**2 * scale_factor if t <= time2 else dist2

        # Update rockets
        for parts, x, y in [(rocket1, x1, rocket1_y), (rocket2, x2, rocket2_y)]:
            body, nose, left_fin, right_fin = parts
            body.set_xy((x, y-0.2))
            nose.set_xy([[x+1.5, y-0.2],[x+2.0, y],[x+1.5, y+0.2]])
            left_fin.set_xy([[x+0.5, y-0.2],[x+0.5, y-0.35],[x+0.8, y-0.2]])
            right_fin.set_xy([[x+0.5, y+0.2],[x+0.5, y+0.35],[x+0.8, y+0.2]])

        # Update rocket labels
        label1.set_position((x1 + 0.75, rocket1_y))
        label2.set_position((x2 + 0.75, rocket2_y))

        # Update flames
        for flames, x, y in [(flames1, x1, rocket1_y),(flames2, x2, rocket2_y)]:
            for f in flames:
                length = random.uniform(0.2,0.6)
                offset_y = random.uniform(-0.15,0.15)
                coords = f.get_xy()
                coords[:,0] = [x, x-length, x]
                coords[:,1] = [y+offset_y, y+offset_y/2, y+offset_y]
                f.set_xy(coords)
                f.set_color(random.choice(["orange","yellow","red"]))

        # Move stars downward
        for i in range(star_count):
            stars_y[i] -= 0.1
            if stars_y[i] < 0:
                stars_y[i] = height
                stars_x[i] = random.uniform(0,width)
        star_scatter.set_offsets(list(zip(stars_x, stars_y)))

        return rocket1 + rocket2 + flames1 + flames2 + [star_scatter, label1, label2]

    ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=100, blit=True, repeat=False)
    plt.show()

if __name__ == "__main__":
    plt.style.use('dark_background')
    plt.rcParams['axes.facecolor'] = 'black'
    time1 = float(input("Enter duration of first rocket (seconds): "))
    accel1 = float(input("Enter acceleration of first rocket: "))
    time2 = float(input("Enter duration of second rocket (seconds): "))
    accel2 = float(input("Enter acceleration of second rocket: "))
    rocket_dual_animation(time1, accel1, time2, accel2)

