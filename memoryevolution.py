import numpy as np
import random
from manimlib import *


class InteractiveSlides(InteractiveScene):
    def construct(self):
        self.camera.background_rgba = [0.05, 0.05, 0.1, 1]
        self.current_slide = 0
        self.slides_content = []
        self.slide_transitions = []
        self.create_all_slides()

        nav_bg = Rectangle(width=FRAME_WIDTH, height=0.5, fill_color=BLACK, fill_opacity=0.7, stroke_width=0).to_edge(
            DOWN, buff=0
        )
        self.add(nav_bg)

        self.progress_bar_bg = Rectangle(
            width=nav_bg.get_width(), height=0.01, fill_color=GREY_E, fill_opacity=0.3, stroke_width=0
        ).move_to(nav_bg.get_top(), DOWN)
        self.add(self.progress_bar_bg)

        initial_progress = 1 / len(self.slides_content)
        self.progress_bar = Rectangle(
            width=nav_bg.get_width() * initial_progress, height=0.01, fill_color=BLUE, fill_opacity=1, stroke_width=0
        ).move_to(self.progress_bar_bg, LEFT)
        self.add(self.progress_bar)

        self.counter = (
            VGroup(Text(f"{self.current_slide + 1}/{len(self.slides_content)}", font_size=16, color=WHITE))
            .arrange(RIGHT, buff=0.2)
            .to_corner(DR, buff=0.15)
        )
        self.add(self.counter)

        self.title_bar = Rectangle(
            width=FRAME_WIDTH, height=0.5, fill_color=BLACK, fill_opacity=0.7, stroke_width=0
        ).to_edge(UP, buff=0)
        self.add(self.title_bar)

        self.presentation_title = (
            Text("The Search for Memory Augmented Architectures", font_size=20)
            .to_corner(UL, buff=0.15)
            .set_color(BLUE_B)
        )
        self.add(self.presentation_title)
        self.show_slide(0, animate=False)

    def start_slide_animations(self, slide_num):
        if slide_num == 0 and hasattr(self, "signal_flow") and hasattr(self, "synapse"):

            def update_signal(mob, dt):
                if not hasattr(mob, "progress"):
                    mob.progress = 0
                    mob.direction = 1

                mob.progress += dt * 0.5 * mob.direction

                if mob.progress >= 1:
                    mob.progress = 1
                    mob.direction = -1
                elif mob.progress <= 0:
                    mob.progress = 0
                    mob.direction = 1

                new_pos = self.synapse.point_from_proportion(mob.progress)
                mob.move_to(new_pos)

                mob.set_fill(opacity=0.5 + 0.5 * np.sin(mob.progress * PI))

            self.signal_flow.add_updater(update_signal)

        elif slide_num == 4 and hasattr(self, "hebb_activity_b") and hasattr(self, "hebb_activity_b"):

            def update_activity_a(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                scale = 1 + 0.5 * np.sin(mob.time * PI)
                opacity = 0.3 + 0.7 * np.sin(mob.time * PI)

                mob.set_width(0.1 * scale)
                mob.set_fill(opacity=opacity)

            def update_activity_b(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                scale = 1 + 0.5 * np.sin((mob.time - 0.8) * PI)
                opacity = 0.3 + 0.7 * np.sin((mob.time - 0.8) * PI)

                mob.set_width(0.1 * scale)
                mob.set_fill(opacity=opacity)

            self.hebb_activity_a.add_updater(update_activity_a)
            self.hebb_activity_b.add_updater(update_activity_b)

        elif slide_num == 6 and hasattr(self, "action_potential_ion"):

            def update_ion(mob, dt):
                if not hasattr(mob, "progress"):
                    mob.progress = 0
                    mob.direction = 1

                mob.progress += dt * 0.3 * mob.direction

                if mob.progress >= 1:
                    mob.progress = 1
                    mob.direction = -1
                elif mob.progress <= 0:
                    mob.progress = 0
                    mob.direction = 1

                x_pos = -5 + mob.progress * self.membrane.get_width()
                mob.move_to([x_pos, mob.get_y(), 0])

            self.action_potential_ion.add_updater(update_ion)

            if hasattr(self, "gene_switch") and hasattr(self, "gene_bg"):

                def update_gene_switch(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                    mob.time += dt

                    switch_pos = 0.2 * np.sin(mob.time * 0.5 * PI)
                    mob.move_to(self.gene_bg.get_center() + switch_pos * RIGHT)

                self.gene_switch.add_updater(update_gene_switch)

        elif (
            slide_num == 7
            and hasattr(self, "signal_pulses_6")
            and hasattr(self, "gates_6")
            and hasattr(self, "output_node_6")
        ):

            def update_signal_pulses(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                # Signal pulses travel from input nodes through the network
                for i, pulse in enumerate(self.signal_pulses_6):
                    # Stagger the pulses based on signal strength (stronger signals travel first)
                    phase_offset = i * 0.4  # S1 (strongest) goes first, then S2, then S3
                    pulse_cycle = (mob.time + phase_offset) % 3.0

                    if pulse_cycle < 1.0:
                        # Pulse at input node
                        progress = pulse_cycle
                        opacity = 0.8 * np.sin(progress * PI) * (1.0 - (3 - i) * 0.3)
                        pulse.set_opacity(opacity)
                        pulse.move_to(self.signal_nodes_6[i][0].get_center())
                    elif pulse_cycle < 1.5:
                        # Pulse traveling to process node
                        progress = (pulse_cycle - 1.0) / 0.5
                        start_pos = self.signal_nodes_6[i][0].get_center()
                        end_pos = self.process_nodes_6[i].get_center()
                        pulse.move_to(start_pos + progress * (end_pos - start_pos))
                        opacity = 0.6 * (1.0 - (3 - i) * 0.3)
                        pulse.set_opacity(opacity)
                    elif pulse_cycle < 2.0:
                        # Pulse at process node
                        progress = (pulse_cycle - 1.5) / 0.5
                        opacity = 0.5 * np.sin(progress * PI) * (1.0 - (3 - i) * 0.3)
                        pulse.set_opacity(opacity)
                        pulse.move_to(self.process_nodes_6[i].get_center())
                    else:
                        pulse.set_opacity(0)

            def update_noise(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                # Noise flickers randomly
                noise_intensity = 0.3 + 0.2 * np.sin(mob.time * 5 * PI) * np.sin(mob.time * 7 * PI)
                self.noise_node_6[0].set_opacity(noise_intensity)

            def update_process_nodes(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                # Process nodes activate when signals arrive
                for i, node in enumerate(self.process_nodes_6):
                    phase_offset = i * 0.4
                    activation_time = (mob.time + phase_offset) % 3.0

                    if 1.5 < activation_time < 2.5:
                        # Node activates with non-linear transformation
                        progress = activation_time - 1.5
                        intensity = 0.9 * np.sin(progress * PI)

                        # Stronger signals create stronger activations
                        strength_factor = 1.0 - (3 - i) * 0.2
                        node.set_opacity(0.3 + intensity * 0.7 * strength_factor)

                        # Slight pulsing effect
                        scale = 1.0 + 0.1 * np.sin(progress * 2 * PI)
                        node.scale(scale / node.get_width() * 0.3)
                    else:
                        node.set_opacity(0.8)
                        node.scale(0.3 / node.get_width())

            def update_gates(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                # Gates respond to processed signals
                gate_cycle = mob.time % 3.0

                if 2.0 < gate_cycle < 3.0:
                    # Gate 0 (Open) - strong signal passes through
                    gate_progress = gate_cycle - 2.0
                    self.gates_6[0][0].set_opacity(0.3 + 0.6 * np.sin(gate_progress * PI))
                    self.gates_6[0][2].set_opacity(0.9 + 0.1 * np.sin(gate_progress * 2 * PI))

                    # Gate 1 (Partial) - medium signal partially passes
                    partial_intensity = 0.6 * np.sin(gate_progress * PI)
                    self.gates_6[1][0].set_opacity(0.2 + partial_intensity * 0.4)
                    self.gates_6[1][2].set_opacity(0.6 + partial_intensity * 0.3)

                    # Gate 2 (Blocked) - weak signal blocked, shows rejection
                    if gate_progress < 0.3:
                        reject_flash = np.sin(gate_progress * PI / 0.3)
                        self.gates_6[2][0].set_opacity(0.8 + reject_flash * 0.2)
                else:
                    self.gates_6[0][0].set_opacity(0.3)
                    self.gates_6[0][2].set_opacity(0.9)
                    self.gates_6[1][0].set_opacity(0.2)
                    self.gates_6[1][2].set_opacity(0.6)
                    self.gates_6[2][0].set_opacity(0.8)

            def update_output_glow(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                output_cycle = mob.time % 3.0

                if output_cycle > 2.3:
                    # Output activates after gates process signals
                    output_progress = (output_cycle - 2.3) / 0.7

                    # Strong pulsing effect when receiving clean signal
                    glow_intensity = 0.5 + 0.5 * np.sin(output_progress * PI)
                    self.output_node_6[0].set_opacity(glow_intensity)

                    # Slight size pulse
                    scale = 1.0 + 0.15 * np.sin(output_progress * PI)
                    self.output_node_6[0].scale(scale / self.output_node_6[0].get_width() * 0.5)
                else:
                    self.output_node_6[0].set_opacity(0.9)
                    self.output_node_6[0].scale(0.5 / self.output_node_6[0].get_width())

            self.signal_pulses_6.add_updater(update_signal_pulses)
            self.noise_node_6.add_updater(update_noise)
            self.process_nodes_6.add_updater(update_process_nodes)
            self.gates_6.add_updater(update_gates)
            self.output_node_6.add_updater(update_output_glow)

        elif slide_num == 8:
            if hasattr(self, "consensus_icons_7"):
                hippo_icon = self.consensus_icons_7[0]

                # Find gateway arrows in the hippo_icon
                gateway_arrows = None
                for submob in hippo_icon:
                    if isinstance(submob, VGroup) and len(submob) > 0:
                        # Check if this is the gateway arrows group
                        if isinstance(submob[0], Arrow):
                            gateway_arrows = submob
                            break

                if gateway_arrows:

                    def update_gateway_flow(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                        mob.time += dt

                        # Pulsing opacity for arrows to show flow
                        for i, arrow in enumerate(mob):
                            if i % 2 == 0:  # Inward arrows
                                opacity = 0.3 + 0.5 * np.sin(mob.time * 2 * PI)
                            else:  # Outward arrows
                                opacity = 0.3 + 0.5 * np.sin(mob.time * 2 * PI + PI / 2)
                            arrow.set_fill(opacity=opacity)

                    gateway_arrows.add_updater(update_gateway_flow)

            if hasattr(self, "consensus_icons_7") and len(self.consensus_icons_7) > 1:
                multimodal_icon = self.consensus_icons_7[1]

                def update_multimodal_connections(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                    mob.time += dt

                    # Find the connecting lines (they should be Line objects)
                    line_index = 0
                    for submob in mob:
                        if isinstance(submob, Line):
                            # Create a wave effect traveling along connections
                            phase = (mob.time + line_index * 0.3) % 2.0
                            if phase < 1.0:
                                opacity = 0.3 + 0.5 * np.sin(phase * PI)
                                submob.set_stroke(opacity=opacity)
                            else:
                                submob.set_stroke(opacity=0.3)
                            line_index += 1

                multimodal_icon.add_updater(update_multimodal_connections)

            if hasattr(self, "consensus_icons_7") and len(self.consensus_icons_7) > 2:
                network_icon = self.consensus_icons_7[2]

                def update_network_activity(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                        mob.active_node = 0
                    mob.time += dt

                    # Every 0.5 seconds, activate a different node
                    if mob.time > 0.5:
                        mob.time = 0
                        mob.active_node = (mob.active_node + 1) % 9  # 3 core + 6 peripheral

                    # Find and animate nodes
                    node_index = 0
                    for submob in mob:
                        if isinstance(submob, Circle):
                            if node_index == mob.active_node:
                                # Active node pulses
                                scale = 1.2 + 0.2 * np.sin(mob.time * 4 * PI)
                                if node_index < 3:  # Core node
                                    submob.set_fill(opacity=1.0)
                                    submob.scale(scale / submob.get_width() * 0.05)
                                else:  # Peripheral node
                                    submob.set_fill(opacity=0.9)
                                    submob.scale(scale / submob.get_width() * 0.03)
                            else:
                                # Inactive nodes
                                if node_index < 3:
                                    submob.set_fill(opacity=0.8)
                                    submob.scale(0.05 / submob.get_width())
                                else:
                                    submob.set_fill(opacity=0.5)
                                    submob.scale(0.03 / submob.get_width())
                            node_index += 1

                network_icon.add_updater(update_network_activity)

            if hasattr(self, "consensus_icons_7") and len(self.consensus_icons_7) > 3:
                transfer_icon = self.consensus_icons_7[3]

                def update_transfer_flow(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                        mob.particles = []
                    mob.time += dt

                    # Create particles flowing between rectangles
                    if len(mob.particles) < 3 and mob.time % 0.5 < dt:
                        particle = Circle(radius=0.02, fill_color=YELLOW, fill_opacity=0.8, stroke_width=0)
                        # Alternate between top and bottom arrows
                        if len(mob.particles) % 2 == 0:
                            particle.move_to(mob[0].get_right() + 0.03 * UP)
                            particle.direction = 1
                        else:
                            particle.move_to(mob[3].get_left() + 0.03 * DOWN)
                            particle.direction = -1
                        particle.progress = 0
                        mob.particles.append(particle)
                        mob.add(particle)

                    # Update particle positions
                    particles_to_remove = []
                    for particle in mob.particles:
                        particle.progress += dt * 2
                        if particle.progress >= 1:
                            particles_to_remove.append(particle)
                        else:
                            if particle.direction == 1:
                                start = mob[0].get_right() + 0.03 * UP
                                end = mob[3].get_left() + 0.03 * UP
                            else:
                                start = mob[3].get_left() + 0.03 * DOWN
                                end = mob[0].get_right() + 0.03 * DOWN

                            particle.move_to(start + particle.progress * (end - start))
                            particle.set_fill(opacity=0.8 * (1 - particle.progress * 0.5))

                    # Remove completed particles
                    for particle in particles_to_remove:
                        mob.remove(particle)
                        mob.particles.remove(particle)

                transfer_icon.add_updater(update_transfer_flow)

            if hasattr(self, "consensus_icons_7") and len(self.consensus_icons_7) > 4:
                consolidation_icon = self.consensus_icons_7[4]

                def update_consolidation(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                    mob.time += dt

                    # Find the sleep label (Text with "z")
                    for submob in mob:
                        if isinstance(submob, Text) and submob.get_text() == "z":
                            # Floating Z animation
                            y_offset = 0.02 * np.sin(mob.time * 2 * PI)
                            submob.shift(y_offset * UP)
                            # Pulsing opacity
                            opacity = 0.5 + 0.5 * np.sin(mob.time * 3 * PI)
                            submob.set_fill(opacity=opacity)

                consolidation_icon.add_updater(update_consolidation)

            if hasattr(self, "research_icons_7"):
                # False memory implantation animation
                if len(self.research_icons_7) > 0:
                    false_mem_icon = self.research_icons_7[0]

                    def update_false_memory(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                        mob.time += dt

                        # Find the false memory square (red one)
                        for submob in mob:
                            if isinstance(submob, Square) and submob.get_fill_color() == RED:
                                # Glitch effect
                                if np.random.random() < 0.05:  # 5% chance per frame
                                    submob.shift(0.01 * np.random.choice([1, -1, -1, 1]))
                                else:
                                    # Return to original position
                                    submob.move_to(mob[0].get_center() + 0.1 * RIGHT + 0.1 * DOWN)

                    false_mem_icon.add_updater(update_false_memory)

                # Optogenetic erasing animation
                if len(self.research_icons_7) > 1:
                    erase_icon = self.research_icons_7[1]

                    def update_optogenetic(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                        mob.time += dt

                        # Find laser beam components
                        for submob in mob:
                            if isinstance(submob, VGroup) and len(submob) > 1:
                                # This should be the laser_beam group
                                for part in submob:
                                    if isinstance(part, Polygon):  # The beam itself
                                        # Pulsing laser
                                        opacity = 0.3 + 0.3 * np.sin(mob.time * 4 * PI)
                                        part.set_fill(opacity=opacity)

                        # Find and fade the targeted engram
                        if hasattr(mob, "engram_cluster"):
                            target = mob.engram_cluster[0]
                            fade_opacity = 0.8 * (1 - 0.5 * np.sin(mob.time * 2 * PI))
                            target.set_fill(opacity=fade_opacity)

                    erase_icon.add_updater(update_optogenetic)

                # Neural pathway manipulation animation
                if len(self.research_icons_7) > 2:
                    manip_icon = self.research_icons_7[2]

                    def update_manipulation(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                            mob.knob_positions = [0.3, 0.8, 0.5]
                            mob.target_positions = [0.7, 0.2, 0.9]
                        mob.time += dt

                        # Smoothly animate knobs to new positions
                        for i in range(3):
                            current = mob.knob_positions[i]
                            target = mob.target_positions[i]
                            mob.knob_positions[i] += (target - current) * dt * 0.5

                            # When close to target, pick new target
                            if abs(mob.knob_positions[i] - target) < 0.05:
                                mob.target_positions[i] = np.random.uniform(0.1, 0.9)

                        # Update knob positions visually
                        knob_index = 0
                        for submob in mob:
                            if isinstance(submob, VGroup):  # control_knobs group
                                for j in range(0, len(submob), 2):  # Every other element is a knob
                                    if j + 1 < len(submob) and isinstance(submob[j + 1], Circle):
                                        knob = submob[j + 1]
                                        base = submob[j]
                                        if knob_index < 3:
                                            new_y = base.get_bottom()[1] + mob.knob_positions[knob_index] * 0.08
                                            knob.move_to([knob.get_center()[0], new_y, 0])
                                            knob_index += 1

                    manip_icon.add_updater(update_manipulation)

                if len(self.research_icons_7) > 3:
                    prosthetic_icon = self.research_icons_7[3]

                    def update_prosthetic(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                        mob.time += dt

                        # Animate data flow dots
                        dot_index = 0
                        for submob in mob:
                            if isinstance(submob, Circle) and submob.get_radius() < 0.02:
                                # This is a data flow dot
                                phase = (mob.time + dot_index * 0.3) % 1.0
                                opacity = 0.8 * np.sin(phase * PI)
                                submob.set_fill(opacity=opacity)
                                dot_index += 1

                    prosthetic_icon.add_updater(update_prosthetic)

                if len(self.research_icons_7) > 4:
                    prediction_icon = self.research_icons_7[4]

                    def update_prediction(mob, dt):
                        if not hasattr(mob, "time"):
                            mob.time = 0
                        mob.time += dt

                        # Find the future circle (dashed) and make it pulse
                        for submob in mob:
                            if isinstance(submob, DashedVMobject):
                                opacity = 0.5 + 0.5 * np.sin(mob.time * 2 * PI)
                                submob.set_stroke(opacity=opacity)

                    prediction_icon.add_updater(update_prediction)

            if hasattr(self, "timeline_points_7"):

                def update_timeline_highlights(mob, dt):
                    if not hasattr(mob, "time"):
                        mob.time = 0
                        mob.current_highlight = 0
                    mob.time += dt

                    # Every 2 seconds, highlight next point
                    if mob.time > 2.0:
                        mob.time = 0
                        mob.current_highlight = (mob.current_highlight + 1) % len(mob)

                    # Apply highlighting
                    for i, point_group in enumerate(mob):
                        if i == mob.current_highlight:
                            # Find the circle and make it glow
                            for submob in point_group:
                                if isinstance(submob, Circle) or (
                                    isinstance(submob, VGroup) and len(submob) > 0 and isinstance(submob[0], Circle)
                                ):
                                    glow_scale = 1.2 + 0.1 * np.sin(mob.time * 4 * PI)
                                    if isinstance(submob, VGroup):
                                        submob[0].scale(glow_scale / submob[0].get_width() * 0.06)
                                    else:
                                        submob.scale(glow_scale / submob.get_width() * 0.06)

                self.timeline_points_7.add_updater(lambda m, dt: update_timeline_highlights(self.timeline_points_7, dt))

        elif slide_num == 14 and hasattr(self, "tm_gene_switch") and hasattr(self, "tm_gene_bg"):
            def update_tm_gene_switch(mob, dt):
                if not hasattr(mob, "time"):
                    mob.time = 0
                mob.time += dt

                switch_pos = 0.2 * np.sin(mob.time * 0.5 * PI)
                mob.move_to(self.tm_gene_bg.get_center() + switch_pos * RIGHT)

            self.tm_gene_switch.add_updater(update_tm_gene_switch)

    def create_all_slides(self):
        title = Text("Computational Memory", font_size=42, weight=BOLD).set_color(BLUE_A)
        subtitle = Text("Neuroscience, Psychology & Computational Systems", font_size=22).set_color(BLUE_B)

        # Create neuron-like decorative elements
        # Neuron 1
        neuron1 = Circle(radius=0.4, stroke_color=BLUE_D, stroke_width=2.5, fill_opacity=0)
        neuron1_body = Circle(radius=0.3, color=BLUE, fill_opacity=0.5, stroke_width=0)
        neuron1_body.shift(2 * LEFT + 1.5 * UP)
        neuron1.shift(2 * LEFT + 1.5 * UP)

        # Neuron 2
        neuron2 = Circle(radius=0.4, stroke_color=PURPLE_D, stroke_width=2.5, fill_opacity=0)
        neuron2_body = Circle(radius=0.3, color=PURPLE, fill_opacity=0.5, stroke_width=0)
        neuron2_body.shift(2 * RIGHT + 1.5 * UP)
        neuron2.shift(2 * RIGHT + 1.5 * UP)

        # Create dendrite-like branches
        dendrites1 = VGroup()
        for angle in [-PI / 4, -PI / 6, -PI / 8, PI / 4, PI / 6, PI / 8]:
            start_point = neuron1_body.get_center() + neuron1_body.get_radius() * np.array(
                [np.cos(angle + PI), np.sin(angle + PI), 0]
            )
            end_point = start_point + 0.5 * np.array([np.cos(angle + PI), np.sin(angle + PI), 0])
            branch = Line(start_point, end_point, color=BLUE, stroke_width=1.5)
            dendrites1.add(branch)

        axon1 = Line(
            neuron1.get_right(),
            neuron1.get_right() + 0.8 * RIGHT,
            stroke_color=BLUE_D,
            stroke_width=2,
        )
        dendrites1.add(axon1)

        dendrites2 = VGroup()
        for angle in [PI / 4, PI / 6, PI / 8, -PI / 4, -PI / 6, -PI / 8]:
            start_point = neuron2_body.get_center() + neuron2_body.get_radius() * np.array(
                [np.cos(angle), np.sin(angle), 0]
            )
            end_point = start_point + 0.5 * np.array([np.cos(angle), np.sin(angle), 0])
            branch = Line(start_point, end_point, color=PURPLE, stroke_width=1.5)
            dendrites2.add(branch)

        axon2 = Line(
            neuron2.get_left(),
            neuron2.get_left() + 0.8 * LEFT,
            stroke_color=PURPLE_D,
            stroke_width=2,
        )
        dendrites2.add(axon2)

        # Create synapse connection
        synapse = Line(axon1.get_right(), axon2.get_left(), color=GREEN, stroke_width=2)

        # Add synaptic terminals (dots)
        terminal_dots = VGroup()
        start_terminal = Circle(radius=0.06, fill_color=GREEN, fill_opacity=1.0, stroke_width=0)
        start_terminal.move_to(synapse.point_from_proportion(0.04))

        end_terminal = Circle(radius=0.06, fill_color=GREEN, fill_opacity=1.0, stroke_width=0)
        end_terminal.move_to(synapse.point_from_proportion(0.96))

        positions = [0.25, 0.35, 0.65, 0.75]
        for i, pos in enumerate(positions):
            opacity = 0.8 if i % 2 == 0 else 0.6
            dot = Circle(radius=0.045, fill_color=GREEN, fill_opacity=opacity, stroke_width=0)
            dot.move_to(synapse.point_from_proportion(pos))
            terminal_dots.add(dot)

        terminal_dots.add(start_terminal, end_terminal)
        neuron_a_label = Text("Neuron A", font_size=12).set_color(BLUE_D)
        neuron_a_label.next_to(neuron1_body, DOWN, buff=0.2)

        neuron_b_label = Text("Neuron B", font_size=12).set_color(PURPLE_D)
        neuron_b_label.next_to(neuron2_body, DOWN, buff=0.2)

        synapse_label = Text("Synapse & Neurotransmitter", font_size=10).set_color(GREEN)
        synapse_label.next_to(synapse.get_center(), UP, buff=0.15)

        axon1_label = Text("Axon A", font_size=8).set_color(BLUE_D)
        axon1_label.next_to(axon1.get_center(), DOWN, buff=0.15)
        axon2_label = Text("Axon B", font_size=8).set_color(PURPLE_D)
        axon2_label.next_to(axon2.get_center(), DOWN, buff=0.15)

        signal_flow = Circle(
            radius=0.03,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0,
        )
        signal_flow.move_to(synapse.point_from_proportion(0.15))
        self.signal_flow = signal_flow
        self.synapse = synapse

        # Combine all neural elements
        neural_visual = VGroup(
            neuron1_body,
            neuron1,
            neuron2_body,
            neuron2,
            dendrites1,
            dendrites2,
            synapse,
            terminal_dots,
            signal_flow,
            neuron_a_label,
            neuron_b_label,
            synapse_label,
            axon1_label,
            axon2_label,
        ).scale(1.2)

        network_3d = VGroup()

        back_positions = [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)]
        back_nodes = []
        for x, y in back_positions:
            node = Circle(radius=0.1, fill_color="#2b3b55", fill_opacity=0.5, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            back_nodes.append(node)
            network_3d.add(node)

        middle_positions = [(-0.8, -0.2), (0.8, -0.2), (0, -0.8), (-0.8, 0.2), (0.8, 0.2), (0, 0.8)]
        middle_nodes = []
        for x, y in middle_positions:
            node = Circle(radius=0.13, fill_color="#77bbff", fill_opacity=0.7, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            middle_nodes.append(node)
            network_3d.add(node)

        front_positions = [(-0.4, 0), (0.4, 0), (0, -0.4), (0, 0.6)]
        front_nodes = []
        for x, y in front_positions:
            node = Circle(radius=0.16, fill_color="#2894ff", fill_opacity=0.9, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            front_nodes.append(node)
            network_3d.add(node)

        backconnections = [
            (0, 0),
            (0, 1),
            (0, 2),
            (0, 3),
            (1, 0),
            (1, 1),
            (1, 2),
            (1, 3),
            (2, 0),
            (2, 1),
            (2, 2),
            (2, 3),
            (3, 0),
            (3, 1),
            (3, 2),
            (3, 3),
        ]
        for (back_idx, front_idx) in backconnections:
            line = Line(
                back_nodes[back_idx].get_center(),
                front_nodes[front_idx].get_center(),
                stroke_color="#324462",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        midconnections = [
            (0, 0),
            (0, 2),
            (1, 1),
            (1, 2),
            (2, 2),
            (3, 0),
            (3, 3),
            (4, 1),
            (4, 3),
            (5, 3),
        ]
        for mid_idx, front_idx in midconnections:
            line = Line(
                middle_nodes[mid_idx].get_center(),
                front_nodes[front_idx].get_center(),
                stroke_color="#5371a3",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        for mid_idx, b_idx in midconnections:
            line = Line(
                middle_nodes[mid_idx].get_center(),
                back_nodes[b_idx].get_center(),
                stroke_color="#324462",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        for i in range(len(front_nodes)):
            for j in range(i + 1, len(front_nodes)):
                line = Line(
                    front_nodes[i].get_center(),
                    front_nodes[j].get_center(),
                    stroke_color="#5371a3",
                    stroke_width=1.5,
                    stroke_opacity=0.7,
                )
                network_3d.add(line)

        network_label = Text("3D Neural Network", font_size=14).set_color(GREY_A)
        network_label.next_to(network_3d, DOWN, buff=0.15)

        network_group = VGroup(network_3d, network_label)
        network_group.shift(0.5 * DOWN)
        network_label.next_to(network_group, DOWN, buff=0.1)

        complete_visual = VGroup(neural_visual, network_group)

        slide1 = VGroup(complete_visual, title, subtitle).arrange(DOWN, buff=0.5)

        # Slide 2: The Localization Debate
        slide2_title = Text("The Localization Debate", font_size=38, weight=BOLD).set_color(BLUE_A)

        text1 = (
            VGroup(
                Text("• Is memory localized or distributed in the brain?", font_size=20, font="Arial"),
                Text("• Karl Lashley's work on memory", font_size=20, font="Arial").set_color(BLUE),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .shift(RIGHT * 0.5)
        )
        text2 = (
            VGroup(
                Text("- The whole brain contributes to memory", font_size=18, font="Arial").set_color(GREY_A),
                Text("- ^ Mass action principle", font_size=18, font="Arial").set_color(GREY_A),
                Text("- ^ Brain's making & recollection of memories", font_size=18, font="Arial").set_color(GREY_A),
                Text("- Memory distributed across brain", font_size=18, font="Arial").set_color(GREY_A),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .shift(RIGHT * 0.5)
        )
        text2.next_to(text1, DOWN, buff=0.15)

        text3 = VGroup(
            Text("• Lashley's search for the Engram", font_size=20, font="Arial").set_color(BLUE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        text4 = (
            VGroup(
                Text("- Memory trace localization", font_size=18, font="Arial").set_color(GREY_A),
                Text("- Temporal cortex involvement", font_size=18, font="Arial").set_color(GREY_A),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .shift(RIGHT * 0.5)
        )
        text4.next_to(text3, DOWN, buff=0.15)

        content2 = VGroup(text1, text2)
        content23 = VGroup(text3, text4)
        content2.shift(2.5 * LEFT)
        content23.shift(2.5 * LEFT)

        brain_outline = Ellipse(width=3, height=2, stroke_color="#3f567c", stroke_width=2)
        brain_outline.shift(2.5 * RIGHT)
        localized_label = Text("Localized", font_size=14).set_color(BLUE)
        localized_label.move_to(brain_outline.get_center() + 2 * LEFT + 1.2 * UP)

        localized_spot = Circle(radius=0.2, fill_color=RED, fill_opacity=0.8, stroke_width=0)
        localized_spot.move_to(brain_outline.get_center() + 0.5 * LEFT + 0.2 * UP)

        question_mark = Text("?", font_size=14).set_color(WHITE)
        question_mark.move_to(localized_spot.get_center())

        vs_text = Text("VS", font_size=18, weight=BOLD).set_color("#FFA500")
        vs_text.move_to(brain_outline.get_center() + 1.2 * UP)

        distributed_label = Text("Distributed", font_size=14).set_color("#22c55e")
        distributed_label.move_to(brain_outline.get_center() + 2 * RIGHT + 1.2 * UP)
        distributed_nodes = VGroup()
        node_positions = [(0.3, -0.3), (0.5, -0.1), (0.4, 0.1), (0.2, 0.2), (0.6, 0.25), (0.35, 0.35)]

        for x, y in node_positions:
            node = Circle(radius=0.08, fill_color="#22c55e", fill_opacity=0.5, stroke_width=0)
            node.move_to(brain_outline.get_center() + x * RIGHT + y * UP)
            distributed_nodes.add(node)

        connections = VGroup()
        for i in range(len(distributed_nodes) - 1):
            line = Line(
                distributed_nodes[i].get_center(),
                distributed_nodes[i + 1].get_center(),
                stroke_width=1,
                stroke_opacity=0.3,
            )
            connections.add(line)

        context_box = Rectangle(
            width=4, height=1.2, fill_color="#1e293b", fill_opacity=0.8, stroke_color="#324462", stroke_width=1
        )
        context_box.shift(2.5 * RIGHT + 2.2 * DOWN)
        context_title = Text("Historical Note", font_size=18).set_color(BLUE)
        context_title.move_to(context_box.get_top() + 0.2 * DOWN)
        context_text = VGroup(
            Text("Lashley's experiments (1920s-1950s)", font_size=14).set_color(WHITE),
            Text("challenged the prevailing localization", font_size=14).set_color(WHITE),
            Text("theory of his time", font_size=14).set_color(WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        context_text.move_to(context_box.get_center() + 0.1 * DOWN)

        visual_elements = VGroup(
            brain_outline,
            localized_label,
            localized_spot,
            question_mark,
            vs_text,
            distributed_label,
            distributed_nodes,
            connections,
            context_box,
            context_title,
            context_text,
        )
        vcontent = VGroup(content2, content23).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        v_arrange = VGroup(vcontent, visual_elements).arrange(RIGHT, buff=1)

        slide2 = VGroup(
            slide2_title,
            v_arrange,
        ).arrange(DOWN, buff=0.5)
        slide2.shift(0.3 * UP)

        # Slide 3: Recording Memories
        slide3_title = Text("Penfield's Electical stimulation experiments", font_size=38, weight=BOLD).set_color(BLUE_A)
        main_concept = Text("Conscious attention → Recording happening in the temporal cortex", font_size=20).set_color(
            ORANGE
        )
        main_concept.shift(2.5 * UP)

        findings_title = Text("Key findings", font_size=20, weight=BOLD).set_color(BLUE)
        findings_content = VGroup(
            Text("• The temporal cortex records events via attention", font_size=18),
            Text("• The record has visual and auditory stimuli", font_size=18),
            Text("• Memory could be evoked by electical stimulation", font_size=18),
            Text("• Evoked memory/recollections != ordinary memories", font_size=18),
            Text("• Memories are constructed by the brain, not replayed", font_size=18),
            Text("• Constructed memories contain false elements and contextual guesses", font_size=18),
            Text("• Memories are not so local afterall", font_size=18),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        findings = VGroup(findings_title, findings_content).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        findings.shift(3 * LEFT + 1.5 * DOWN)

        recon_title = Text("Memory Reconstruction", font_size=16).set_color(BLUE)

        original_blocks = VGroup()
        for i in range(3):
            block = Square(side_length=0.3, fill_color=GREY_B, fill_opacity=0.3, stroke_width=0)
            block.shift(i * 0.4 * RIGHT)
            original_blocks.add(block)

        original_label = Text("Original", font_size=14).set_color(GREY_A)
        original_label.next_to(original_blocks, UP)

        recon_arrow = Arrow(
            start=original_blocks.get_bottom() + 0.2 * DOWN,
            end=original_blocks.get_bottom() + 0.8 * DOWN,
            color=BLUE_B,
            stroke_width=2,
        )
        recon_blocks = VGroup()
        block1 = Square(side_length=0.3, fill_color=GREEN, fill_opacity=0.6, stroke_width=0)
        block2 = Square(side_length=0.3, fill_color=RED, fill_opacity=0.6, stroke_width=0)
        block2.shift(0.4 * RIGHT)
        block3 = Square(side_length=0.3, fill_color=GREEN, fill_opacity=0.6, stroke_width=0)
        block3.shift(0.8 * RIGHT)
        block4 = Square(side_length=0.3, fill_color=YELLOW, fill_opacity=0.6, stroke_width=0)
        block4.shift(1.2 * RIGHT)
        recon_blocks.add(block1, block2, block3, block4)
        recon_blocks.shift(1.2 * DOWN)

        recon_label = Text("Reconstructed", font_size=14).set_color(WHITE)
        recon_label.next_to(recon_blocks, DOWN)

        legend = VGroup()
        false_dot = Dot(radius=0.05, fill_color=RED)
        false_text = Text("False", font_size=12).set_color(RED)
        false_text.next_to(false_dot, RIGHT, buff=0.1)
        false_legend = VGroup(false_dot, false_text).arrange(RIGHT, aligned_edge=LEFT, buff=0.1)

        guess_dot = Dot(radius=0.05, fill_color=YELLOW)
        guess_text = Text("Guessed", font_size=12).set_color(YELLOW)
        guess_text.next_to(guess_dot, RIGHT, buff=0.1)
        guess_legend = VGroup(guess_dot, guess_text).arrange(RIGHT, buff=0.1)

        legend.add(false_legend, guess_legend).arrange(RIGHT, buff=0.5)
        legend.next_to(recon_blocks, DOWN, buff=0.5)

        recon_visual = VGroup(
            recon_title, original_label, original_blocks, recon_arrow, recon_blocks, recon_label, legend
        ).arrange(DOWN, buff=0.2)
        recon_visual.shift(3 * RIGHT + 1 * DOWN).scale(0.9)
        findings_recon = VGroup(findings, recon_visual).arrange(RIGHT, buff=1)

        insight_box = RoundedRectangle(
            width=6,
            height=0.8,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        insight_text = VGroup(
            Text("Construction = Computation", font_size=16, weight=BOLD).set_color("#22c55e"),
            Text("Memories are actively constructed by the brain, not passively replayed", font_size=14).set_color(
                GREY_A
            ),
        ).arrange(DOWN, buff=0.1)
        insight_text.move_to(insight_box)
        insight = VGroup(insight_box, insight_text)
        insight.shift(2.5 * DOWN)

        slide3 = VGroup(
            slide3_title,
            main_concept,
            findings_recon,
            insight,
        ).arrange(DOWN, buff=0.6)
        slide3.shift(0.2 * UP)

        slide3a_title = Text("A shallow representation of Penfield's experiments", font_size=38, weight=BOLD).set_color(
            BLUE_A
        )

        visual_input = RoundedRectangle(
            width=1.5,
            height=0.6,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=0,
        )
        visual_label = Text("Visual", font_size=14).set_color(WHITE)
        visual_label.move_to(visual_input)
        visual_box = VGroup(visual_input, visual_label)

        auditory_input = RoundedRectangle(
            width=1.5,
            height=0.6,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=0,
        )
        auditory_label = Text("Auditory", font_size=14).set_color(WHITE)
        auditory_label.move_to(auditory_input)
        auditory_box = VGroup(auditory_input, auditory_label)

        other_input = RoundedRectangle(
            width=1.5,
            height=0.6,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=0,
        )
        other_label = Text("Other", font_size=14).set_color(WHITE)
        other_label.move_to(other_input)
        other_box = VGroup(other_input, other_label)

        inputs = VGroup(visual_box, auditory_box, other_box).arrange(DOWN, buff=0.4)
        inputs.shift(4 * LEFT + 0.5 * UP)

        attention_circle = Circle(radius=0.6, fill_color=BLUE_B, fill_opacity=0.8, stroke_width=0)
        attention_text = VGroup(
            Text("Attention", font_size=16).set_color(BLACK), Text("(Filter)", font_size=12).set_color(BLACK)
        ).arrange(DOWN, buff=0.02)
        attention_text.move_to(attention_circle)
        attention_gate = VGroup(attention_circle, attention_text)
        attention_gate.shift(2 * LEFT + 0.5 * UP)

        input_arrows = VGroup()
        for input_box in [visual_box, auditory_box, other_box]:
            arrow = Arrow(
                start=input_box.get_right(),
                end=attention_gate.get_left(),
                fill_color="#324462",
                stroke_width=0,
                buff=0.1,
            )
            input_arrows.add(arrow)

        temporal_box = RoundedRectangle(
            width=2,
            height=1.2,
            corner_radius=0.15,
            fill_color="#FFA500",
            fill_opacity=0.7,
            stroke_width=0,
        )
        temporal_text = VGroup(
            Text("Temporal", font_size=16, weight=BOLD).set_color(BLACK),
            Text("Cortex", font_size=16, weight=BOLD).set_color(BLACK),
            Text("(Recording)", font_size=12).set_color(BLACK),
        ).arrange(DOWN, buff=0.02)
        temporal_text.move_to(temporal_box)
        temporal_cortex = VGroup(temporal_box, temporal_text)
        temporal_cortex.shift(0.5 * UP)

        attention_arrow = Arrow(
            start=attention_gate.get_right(),
            end=temporal_cortex.get_left(),
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )
        hippocampus_ellipse = Ellipse(
            width=1.8,
            height=0.8,
            fill_color=PURPLE_D,
            fill_opacity=0.8,
            stroke_width=0,
        )
        hippocampus_text = VGroup(
            Text("Hippocampus", font_size=16, weight=BOLD).set_color(WHITE),
            Text("(Gateway)", font_size=12).set_color(WHITE),
        ).arrange(DOWN, buff=0.05)
        hippocampus_text.move_to(hippocampus_ellipse)
        hippocampus = VGroup(hippocampus_ellipse, hippocampus_text)
        hippocampus.shift(1.5 * DOWN)

        down_arrow = Arrow(
            start=temporal_cortex.get_bottom(),
            end=hippocampus.get_top(),
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )

        up_arrow = Arrow(
            start=hippocampus.get_top() + 0.2 * RIGHT,
            end=temporal_cortex.get_bottom() + 0.2 * RIGHT,
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )

        lightning = VMobject()
        lightning.set_points_as_corners(
            [[0, 0.5, 0], [0.2, 0.2, 0], [-0.1, 0.2, 0], [0.1, -0.2, 0], [-0.2, -0.2, 0], [0, -0.5, 0]]
        )
        lightning.set_fill(YELLOW, opacity=1)
        lightning.set_stroke(ORANGE, width=2)
        lightning.scale(1.2)

        stim_text = VGroup(
            Text("Penfield's", font_size=14).set_color("#FFA500"),
            Text("Stimulation", font_size=14).set_color("#FFA500"),
        ).arrange(DOWN, buff=0.05)
        stim_text.next_to(lightning, UP, buff=0.2)

        stimulation = VGroup(lightning, stim_text)
        stimulation.shift(2.5 * RIGHT + 0.5 * UP)

        recon_box = RoundedRectangle(width=1.8, height=2.2, corner_radius=0.1)
        recon_box.set_stroke("#324462", width=1)
        recon_title = VGroup(
            Text("Reconstructed", font_size=14).set_color(GREY_A),
            Text("Memory", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, buff=0.05)

        real_comp = RoundedRectangle(
            width=1.2,
            height=0.35,
            corner_radius=0.05,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0,
        )
        real_label = Text("Real", font_size=12).set_color(WHITE)
        real_label.move_to(real_comp)

        false_comp = RoundedRectangle(
            width=1.2,
            height=0.35,
            corner_radius=0.05,
            fill_color=RED,
            fill_opacity=0.7,
            stroke_width=0,
        )
        false_label = Text("False", font_size=12).set_color(WHITE)
        false_label.move_to(false_comp)

        guess_comp = RoundedRectangle(
            width=1.2,
            height=0.35,
            corner_radius=0.05,
            fill_color=YELLOW,
            fill_opacity=0.7,
            stroke_width=0,
        )
        guess_label = Text("Guessed", font_size=12).set_color(WHITE)
        guess_label.move_to(guess_comp)

        components = VGroup(
            VGroup(real_comp, real_label), VGroup(false_comp, false_label), VGroup(guess_comp, guess_label)
        ).arrange(DOWN, buff=0.15)

        recon_content = VGroup(recon_title, components).arrange(DOWN, buff=0.3)
        recon_content.move_to(recon_box)

        reconstruction = VGroup(recon_box, recon_content)
        reconstruction.shift(4.5 * RIGHT + 0.5 * UP)

        stim_arrow = DashedVMobject(
            Arrow(
                start=stimulation.get_right(),
                end=reconstruction.get_left(),
                color="#FFA500",
                stroke_width=0.5,
                buff=0.1,
            ),
            num_dashes=50,
        )

        architecture = VGroup(
            inputs,
            input_arrows,
            attention_gate,
            attention_arrow,
            temporal_cortex,
            down_arrow,
            up_arrow,
            hippocampus,
            stimulation,
            stim_arrow,
            reconstruction,
        )

        slide3a = VGroup(
            slide3a_title,
            architecture,
            insight,
        ).arrange(DOWN, buff=0.3)
        slide3a.shift(0.3 * UP)

        # Slide 4: Hebb's Theory
        slide4_title = Text("Hebb's Structural Memory Theory", font_size=38, weight=BOLD).set_color(BLUE_A)

        text1_struct = VGroup(
            Text("Two-level structure of memory ~ Hebb:", font_size=24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)

        text2_struct = (
            VGroup(
                Text("1. 3D lattice-like cell assembly (network)", font_size=20).set_color(GREY_A),
                Text("2. Connection patterns between cells", font_size=20).set_color(GREY_A),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .shift(RIGHT * 0.2)
        )
        text2_struct.next_to(text1_struct, DOWN, buff=0.15)
        structure_text = VGroup(text1_struct, text2_struct)

        network_3d = VGroup()

        back_positions = [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)]
        back_nodes = []
        for x, y in back_positions:
            node = Circle(radius=0.1, fill_color="#2b3b55", fill_opacity=0.5, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            back_nodes.append(node)
            network_3d.add(node)

        middle_positions = [(-0.8, -0.2), (0.8, -0.2), (0, -0.8), (-0.8, 0.2), (0.8, 0.2), (0, 0.8)]
        middle_nodes = []
        for x, y in middle_positions:
            node = Circle(radius=0.13, fill_color="#77bbff", fill_opacity=0.7, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            middle_nodes.append(node)
            network_3d.add(node)

        front_positions = [(-0.4, 0), (0.4, 0), (0, -0.4), (0, 0.6)]
        front_nodes = []
        for x, y in front_positions:
            node = Circle(radius=0.16, fill_color="#2894ff", fill_opacity=0.9, stroke_width=0)
            node.shift(x * RIGHT + y * UP)
            front_nodes.append(node)
            network_3d.add(node)

        backconnections = [
            (0, 0),
            (0, 1),
            (0, 2),
            (0, 3),
            (1, 0),
            (1, 1),
            (1, 2),
            (1, 3),
            (2, 0),
            (2, 1),
            (2, 2),
            (2, 3),
            (3, 0),
            (3, 1),
            (3, 2),
            (3, 3),
        ]
        for b_idx, front_idx in backconnections:
            line = Line(
                back_nodes[b_idx].get_center(),
                front_nodes[front_idx].get_center(),
                stroke_color="#324462",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        midconnections = [
            (0, 0),
            (0, 2),
            (1, 1),
            (1, 2),
            (2, 2),
            (3, 0),
            (3, 3),
            (4, 1),
            (4, 3),
            (5, 3),
        ]
        for mid_idx, front_idx in midconnections:
            line = Line(
                middle_nodes[mid_idx].get_center(),
                front_nodes[front_idx].get_center(),
                stroke_color="#5371a3",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        for mid_idx, b_idx in midconnections:
            line = Line(
                middle_nodes[mid_idx].get_center(),
                back_nodes[b_idx].get_center(),
                stroke_color="#324462",
                stroke_width=1.5,
                stroke_opacity=0.5,
            )
            network_3d.add(line)

        for i in range(len(front_nodes)):
            for j in range(i + 1, len(front_nodes)):
                line = Line(
                    front_nodes[i].get_center(),
                    front_nodes[j].get_center(),
                    stroke_color="#5371a3",
                    stroke_width=1.5,
                    stroke_opacity=0.7,
                )
                network_3d.add(line)

        network_label = Text("3D Neural Network", font_size=14).set_color(GREY_A)
        network_label.next_to(network_3d, DOWN, buff=0.15)

        network_group = VGroup(network_3d, network_label)
        network_group.shift(2.5 * RIGHT + 0.5 * DOWN)

        hebb_title = Text("Hebbian Learning", font_size=18, weight=BOLD).set_color(BLUE)
        hebb_title.shift(2.5 * RIGHT + 1.5 * UP)

        neuron_a = Circle(radius=0.3, fill_color=BLUE, fill_opacity=0.8, stroke_width=0)
        neuron_a.shift(2 * RIGHT)
        label_a = Text("A", font_size=18, weight=BOLD).set_color(WHITE)
        label_a.move_to(neuron_a)

        neuron_b = Circle(radius=0.3, fill_color=RED, fill_opacity=0.8, stroke_width=0)
        neuron_b.shift(4 * RIGHT)
        label_b = Text("B", font_size=18, weight=BOLD).set_color(WHITE)
        label_b.move_to(neuron_b)

        synapse_segments = VGroup()
        seg1 = Line(
            neuron_a.get_right(),
            neuron_a.get_right() + 0.4 * RIGHT,
            stroke_color=GREEN,
            stroke_width=3,
            stroke_opacity=0.4,
        )
        seg2 = Line(
            seg1.get_end(),
            seg1.get_end() + 0.4 * RIGHT,
            stroke_color=GREEN,
            stroke_width=3,
            stroke_opacity=0.6,
        )
        seg3 = Line(
            seg2.get_end(),
            neuron_b.get_left(),
            stroke_color=GREEN,
            stroke_width=4,
            stroke_opacity=0.8,
        )
        synapse_segments.add(seg1, seg2, seg3)

        synapse_label = Text("Strengthening", font_size=14).set_color(GREEN)
        synapse_label.next_to(synapse_segments, UP, buff=0.1)

        activity_a = Circle(radius=0.05, fill_color="#FFA500", fill_opacity=0.8, stroke_width=0)
        activity_a.next_to(neuron_a, UP, buff=0.2)

        activity_b = Circle(radius=0.05, fill_color="#FFA500", fill_opacity=0.8, stroke_width=0)
        activity_b.next_to(neuron_b, UP, buff=0.2)

        pre_label = Text("Pre-synaptic", font_size=14).set_color(BLUE)
        pre_label.next_to(neuron_a, DOWN, buff=0.3)

        post_label = Text("Post-synaptic", font_size=14).set_color(RED)
        post_label.next_to(neuron_b, DOWN, buff=0.3)

        self.hebb_activity_a = activity_a
        self.hebb_activity_b = activity_b

        hebb_diagram = VGroup(
            neuron_a,
            label_a,
            neuron_b,
            label_b,
            synapse_segments,
            synapse_label,
            activity_a,
            activity_b,
            pre_label,
            post_label,
        )
        hebb_group = VGroup(hebb_title, hebb_diagram).arrange(DOWN, buff=0.3)
        hebb_group.shift(2.5 * RIGHT + 0.2 * DOWN)

        quote_box = RoundedRectangle(
            width=6,
            height=1.2,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )

        hebb_quote = VGroup(
            Text('"When an axon of cell A is near enough to excite a cell B', font_size=16, slant=ITALIC).set_color(
                GREY_A
            ),
            Text("and repeatedly takes part in firing it, some growth process", font_size=16, slant=ITALIC).set_color(
                GREY_A
            ),
            Text(
                "increases A's efficiency as one of the cells firing B ~ Donald Hebb\"", font_size=16, slant=ITALIC
            ).set_color(GREY_A),
        ).arrange(DOWN, buff=0.1)
        hebb_quote.move_to(quote_box)

        quote_group = VGroup(quote_box, hebb_quote)
        quote_group.shift(1.8 * DOWN)

        simple_quote = Text('"Cells that fire together wire together"', font_size=16, weight=BOLD).set_color(ORANGE)
        simple_quote.shift(2.8 * DOWN)

        left_sec = VGroup(structure_text, network_group).arrange(DOWN, buff=0.15)
        hebb_net_learning = VGroup(left_sec, hebb_group).arrange(RIGHT, buff=2)
        hebb_theory = VGroup(hebb_net_learning, quote_group).arrange(DOWN, buff=0.5)

        slide4 = VGroup(
            slide4_title,
            hebb_theory,
            simple_quote,
        ).arrange(DOWN, buff=0.25)
        slide2.shift(0.3 * UP)

        slide4a_title = Text("Hippocampus: The Encoder & Gateway", font_size=38, weight=BOLD).set_color(BLUE_A)

        hm_box = RoundedRectangle(
            width=5,
            height=1.7,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        hm_title = Text("The Famous Patient HM (Henry Molaison) contributions", font_size=16, weight=BOLD).set_color(
            BLUE
        )
        hm_content = VGroup(
            Text("• Hippocampi destruction → no new memories", font_size=14).set_color(GREY_A),
            Text("• Memories are not stored in the hippocampus", font_size=14).set_color(GREY_A),
            Text("• Hippocampus is required for the brain to create memories", font_size=14).set_color(GREY_A),
            Text("• Hippocampus consolidates memories: from short to long-term (sleep)", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        hm_text = VGroup(hm_title, hm_content).arrange(DOWN, buff=0.2)
        hm_text.move_to(hm_box)
        hm_case = VGroup(hm_box, hm_text)
        hm_case.move_to(3.8 * LEFT + 1.8 * UP)

        hippocampus_main = RoundedRectangle(
            width=2,
            height=1,
            corner_radius=0.1,
            stroke_color=ORANGE,
            stroke_width=1,
        )
        hippo_label_main = Text("Hippocampus", font_size=14, weight=BOLD).set_color(WHITE)
        hippo_label_main.move_to(hippocampus_main)

        grid_box = Rectangle(width=1.2, height=0.8, stroke_color=BLUE, stroke_width=1)
        grid_lines = VGroup()
        num_cells = 5
        cell_width = grid_box.get_width() / num_cells
        cell_height = grid_box.get_height() / num_cells
        for i in range(num_cells + 1):
            y = grid_box.get_bottom()[1] + i * cell_height
            h_line = Line(
                grid_box.get_left() + y * UP,
                grid_box.get_right() + y * UP,
                stroke_color=BLUE,
                stroke_width=0.5,
            )
            grid_lines.add(h_line)

        for i in range(num_cells + 1):
            x = grid_box.get_left()[0] + i * cell_width
            v_line = Line(
                grid_box.get_top() + x * RIGHT,
                grid_box.get_bottom() + x * RIGHT,
                stroke_color=BLUE,
                stroke_width=0.5,
            )
            grid_lines.add(v_line)

        grid_label = Text("Grid Cells", font_size=12).set_color(BLUE)
        grid_label.next_to(grid_box, UP, buff=0.1)
        grid_cells = VGroup(grid_box, grid_lines, grid_label)
        grid_cells.move_to(2.5 * LEFT + 1.5 * UP)

        place_cells = VGroup()
        for i in range(3):
            cell = Circle(radius=0.1, fill_color=GREEN, fill_opacity=0.8, stroke_width=0)
            cell.shift((i - 1) * 0.3 * RIGHT)
            place_cells.add(cell)

        place_label = Text("Place Cells", font_size=12).set_color(GREEN)
        place_label.next_to(place_cells, UP, buff=0.15)
        place_group = VGroup(place_cells, place_label)
        place_group.move_to(1.5 * UP)

        grid_arrow = Arrow(
            start=grid_cells.get_right(),
            end=place_group.get_left(),
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )

        sensory_inputs = VGroup()
        sensory_data = [
            ("Vision", "#FFA500"),
            ("Touch", "#abbbd4"),
            ("Smell", GREEN),
            ("Time", RED),
        ]

        for i, (sense, color) in enumerate(sensory_data):
            dot = Circle(radius=0.08, fill_color=color, fill_opacity=1, stroke_width=0)
            label = Text(sense, font_size=11).set_color(color)
            label.next_to(dot, RIGHT, buff=0.1)
            sense_group = VGroup(dot, label)
            sense_group.shift(i * 0.4 * DOWN)
            sensory_inputs.add(sense_group)

        sensory_inputs.move_to(3 * LEFT + 0.2 * DOWN)
        sensory_arrows = VGroup()
        for i, sense_group in enumerate(sensory_inputs):
            arrow = Arrow(
                start=sense_group.get_right(),
                end=hippocampus_main.get_left() + (0.2 - i * 0.1) * UP,
                fill_color="#324462",
                stroke_width=0,
                buff=0.1,
            )
            sensory_arrows.add(arrow)

        brain_regions = VGroup()
        region_data = [
            ("Other Brain Regions", BLUE),
        ]

        for i, (region, color) in enumerate(region_data):
            box = RoundedRectangle(
                width=1.5,
                height=0.4,
                corner_radius=0.05,
                fill_color=color,
                fill_opacity=0.6,
                stroke_width=0,
            )
            label = Text(region, font_size=12).set_color(WHITE)
            label.move_to(box)
            region_group = VGroup(box, label)
            region_group.move_to(i * 0.6 * DOWN)
            brain_regions.add(region_group)

        brain_regions.move_to(3 * RIGHT)
        output_arrows = VGroup()
        for i, region in enumerate(brain_regions):
            arrow = Arrow(
                start=hippocampus_main.get_right(),
                end=region.get_left(),
                fill_color="#324462",
                stroke_width=0,
                buff=0.1,
            )
            output_arrows.add(arrow)

        spatial_title = Text("Spatial Reference Map", font_size=14, weight=BOLD).set_color(BLUE)
        map_box = Rectangle(width=2, height=1.2, stroke_color=BLUE, stroke_width=1)

        place_activations = VGroup()
        activation_data = [(-0.6, 0.4, 0.4), (0, 0.4, 0.8), (0.6, 0.4, 0.4), (-0.3, 0.8, 0.6), (0.3, 0.8, 0.6)]
        for x, y, opacity in activation_data:
            activation = Circle(
                radius=0.15,
                fill_color=BLUE,
                fill_opacity=opacity,
                stroke_width=0,
            )
            activation.shift(x * RIGHT + (y - 0.6) * UP)
            place_activations.add(activation)

        path = VMobject()
        path.set_points_as_corners([[-0.6, -0.2, 0], [0, -0.2, 0], [0.6, -0.2, 0], [0.3, 0.2, 0], [-0.3, 0.2, 0]])
        path.set_stroke("#FFA500", width=1)

        map_content = VGroup(place_activations, path)
        map_content.move_to(map_box)

        okeefe_text = VGroup(
            Text("John O'Keefe's study on animal learning showed:", font_size=14).set_color(GREY_A),
            Text("The hippocampus provides the rest of the brain", font_size=14).set_color(GREY_A),
            Text("with a cognitive map.", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, buff=0.08)
        okeefe_text.next_to(map_box, DOWN, buff=0.1)

        spatial_title.next_to(map_box, UP, buff=0.1)
        spatial_map = VGroup(spatial_title, map_box, map_content, okeefe_text)
        spatial_map.move_to(2.5 * LEFT + 2.2 * DOWN)

        insights_box = RoundedRectangle(
            width=4.5,
            height=2.5,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        insights_title = Text("Key Insights", font_size=16, weight=BOLD).set_color(BLUE)
        insights_content = VGroup(
            Text("• NOT the storage site (engram)", font_size=14).set_color(GREY_A),
            Text("• Hippocampus contains a literal map of the environment", font_size=14).set_color(GREY_A),
            Text("• The place cells in the map encode navigation information", font_size=14).set_color(GREY_A),
            Text("• Hippocampus as an encoder & gateway for memory creation", font_size=14).set_color(GREY_A),
            Text("• Place and grid cells also encode rewards, time & sensory inputs", font_size=14).set_color(GREY_A),
            Text("• Different brain regions are involved in memory creation", font_size=14).set_color(GREY_A),
            Text("• Suggesting distribution + localization function", font_size=14).set_color(GREY_A),
            Text("• Spatial coding can be separate from engram,", font_size=14).set_color(GREY_A),
            Text("• Hence hippocampal engram indexing function", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)

        insights_text = VGroup(insights_title, insights_content).arrange(DOWN, buff=0.15)
        insights_text.move_to(insights_box)
        insights = VGroup(insights_box, insights_text)
        insights.move_to(2 * RIGHT + 2.15 * DOWN)
        grid_place_group = VGroup(
            VGroup(
                Text("Grid cells' activity sends spatial information to place cells.", font_size=14).set_color(BLUE_B),
                Text("A place cell's activity can be predicted from the activity of", font_size=14).set_color(GREY_A),
                Text("grid cells (grid-like network).", font_size=14).set_color(GREY_A),
            ).arrange(DOWN, buff=0.05),
            VGroup(grid_cells, grid_arrow, place_group),
        ).arrange(DOWN, buff=0.1)
        grid_place_group.move_to(2 * RIGHT + 1.6 * UP)
        hpc_large = VGroup(
            hippocampus_main, hippo_label_main, sensory_inputs, sensory_arrows, brain_regions, output_arrows
        )
        hpc_large.move_to(2.2 * RIGHT)

        hippocampus_system = VGroup(grid_place_group, hpc_large)

        slide4a_title.shift(3 * UP)
        slide4a = VGroup(
            slide4a_title,
            hm_case,
            hippocampus_system,
            spatial_map,
            insights,
        )

        # Slide 5: Neural Mechanisms
        slide5_title = Text("Neural Mechanisms of Memory", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide5_title.move_to(3.2 * UP)

        ap_title = Text("Action Potential", font_size=18, weight=BOLD).set_color(BLUE)
        ap_subtitle = Text("(Hodgkin & Huxley)", font_size=14).set_color(GREY_A)
        ap_header = VGroup(ap_title, ap_subtitle).arrange(DOWN, buff=0.1)

        membrane = Rectangle(
            width=4,
            height=0.4,
            fill_color="#1e293b",
            fill_opacity=1,
            stroke_width=2,
            stroke_color=BLUE,
        )

        channels = VGroup()
        channel_positions = [-1.6, -0.8, 0, 0.8, 1.6]
        for pos in channel_positions:
            channel = Rectangle(width=0.3, height=0.4, fill_color=BLUE, fill_opacity=0.8, stroke_width=0)
            channel.move_to(membrane.get_center() + pos * RIGHT)
            channels.add(channel)

        voltage_wave = VMobject()
        voltage_wave.set_points_smoothly([[-2, 0, 0], [-0.7, -0.3, 0], [0, 0, 0], [0.7, 0.3, 0], [2, 0, 0]])
        voltage_wave.set_stroke("#FFA500", width=3)
        voltage_wave.move_to(membrane.get_center())

        ion = Circle(radius=0.06, fill_color="#FFA500", fill_opacity=1, stroke_width=0)
        ion.move_to(membrane.get_left())

        self.action_potential_ion = ion
        self.membrane = membrane

        na_label = Text("Na+ channels", font_size=14).set_color(BLUE)
        na_label.next_to(membrane, DOWN, buff=0.3).shift(LEFT)
        k_label = Text("K+ channels", font_size=14).set_color(BLUE)
        k_label.next_to(membrane, DOWN, buff=0.3).shift(RIGHT)
        ap_description = VGroup(
            Text("The action potential is transmitted through changes in the permeability", font_size=14).set_color(
                GREY_A
            ),
            Text("of the neuron membrane which alters the concentration of sodium and", font_size=14).set_color(GREY_A),
            Text("potasium ions, leading to a rolling wave of depolarisation.", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, buff=0.1)

        ap_visual = VGroup(
            ap_header,
            VGroup(membrane, channels, voltage_wave, ion, na_label, k_label),
            ap_description,
        ).arrange(DOWN, buff=0.2)
        ap_visual.move_to(3 * LEFT + 1.7 * UP)

        switch_title = Text("Molecular Memory Switch", font_size=18, weight=BOLD).set_color(BLUE)

        camp = Circle(radius=0.25, fill_color=ORANGE, fill_opacity=0.8, stroke_width=0)
        camp_label = Text("cAMP", font_size=14, weight=BOLD).set_color(WHITE)
        camp_label.move_to(camp)
        camp_group = VGroup(camp, camp_label)
        camp_group.shift(1.5 * LEFT)

        camp_arrow = Arrow(
            end=camp.get_right(),
            start=camp.get_right() + RIGHT,
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )

        creb = RoundedRectangle(
            width=0.7,
            height=0.4,
            corner_radius=0.05,
            fill_color=GREEN,
            fill_opacity=0.8,
            stroke_width=0,
        )

        creb_label = Text("CREB", font_size=14, weight=BOLD).set_color(WHITE)
        creb_label.move_to(creb)
        creb_group = VGroup(creb, creb_label)
        creb_group.next_to(camp_arrow, RIGHT, buff=0.1)

        gene_bg = RoundedRectangle(
            width=0.65,
            height=0.3,
            corner_radius=0.15,
            fill_color=RED,
            fill_opacity=0.3,
            stroke_width=0,
        )
        gene_switch = Circle(radius=0.1, fill_color=RED, fill_opacity=1, stroke_width=0)
        gene_switch.move_to(gene_bg.get_left() + 0.2 * RIGHT)
        gene_label = Text("Gene ON/OFF", font_size=11).set_color(RED)
        gene_label.next_to(gene_bg, UP, buff=0.1)
        gene_group = VGroup(gene_bg, gene_switch, gene_label)
        gene_group.move_to(3 * RIGHT)

        self.gene_switch = gene_switch
        self.gene_bg = gene_bg

        decision_text = VGroup(
            Text('"Remember or Forget"', font_size=14, slant=ITALIC).set_color(BLUE_C),
            VGroup(
                Text(
                    "CREB (c-amp response element binding) protein turns cyclic AMP gene on & off", font_size=14
                ).set_color(GREY_A),
                Text(
                    "enabling an organism to decide if it wants to remember what it has learned.", font_size=14
                ).set_color(GREY_A),
            ).arrange(DOWN, buff=0.1),
        ).arrange(DOWN, buff=0.1)
        decision_text.next_to(gene_group, DOWN, buff=0.3)
        molecular_content = VGroup(camp_group, camp_arrow, creb_group, gene_group).arrange(RIGHT, buff=0.15)
        molecular_visual = VGroup(
            switch_title,
            molecular_content,
            decision_text,
        ).arrange(DOWN, buff=0.3)
        molecular_visual.move_to(3 * RIGHT + 1.7 * UP)

        components_title = Text("Key Components", font_size=20, weight=BOLD).set_color(BLUE)
        components_list = VGroup(
            Text("• Action Potential - neural signaling", font_size=16),
            Text("• Cyclic AMP - molecule involved memory creation", font_size=16),
            Text("• Cyclic AMP gene - molecular memory switch", font_size=16),
            Text("• CREB protein - gene on and off control", font_size=16),
            Text("• Long-term potentiation", font_size=16),
            Text("• Synaptic plasticity", font_size=16),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        components = VGroup(components_title, components_list).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        components.move_to(4 * LEFT + 1.3 * DOWN)

        ltp_title = Text("Long-Term Potentiation (LTP)", font_size=16, weight=BOLD).set_color(BLUE)

        before_label = Text("Before", font_size=14).set_color(GREY_A)
        before_synapse = Line(
            start=0.5 * LEFT,
            end=0.5 * RIGHT,
            stroke_color=GREEN,
            stroke_width=2,
        )
        before_pre = Circle(radius=0.08, fill_color=BLUE, fill_opacity=1, stroke_width=0)
        before_pre.next_to(before_synapse, LEFT, buff=0)
        before_post = Circle(radius=0.08, fill_color=PURPLE_B, fill_opacity=1, stroke_width=0)
        before_post.next_to(before_synapse, RIGHT, buff=0)
        before_group = VGroup(before_label, VGroup(before_pre, before_synapse, before_post))
        before_group.arrange(DOWN, buff=0.2)

        ltp_arrow = Arrow(start=ORIGIN, end=RIGHT, fill_color="#324462", stroke_width=0)

        after_label = Text("After", font_size=14).set_color(GREY_A)
        after_synapse = Line(start=0.5 * LEFT, end=0.5 * RIGHT, stroke_color=GREEN, stroke_width=4)
        after_pre = Circle(radius=0.08, fill_color=BLUE, fill_opacity=1, stroke_width=0)
        after_pre.next_to(after_synapse, LEFT, buff=0)
        after_post = Circle(radius=0.08, fill_color=PURPLE_B, fill_opacity=1, stroke_width=0)
        after_post.next_to(after_synapse, RIGHT, buff=0)
        after_group = VGroup(after_label, VGroup(after_pre, after_synapse, after_post))
        after_group.arrange(DOWN, buff=0.2)

        ltp_visual = VGroup(ltp_title, VGroup(before_group, ltp_arrow, after_group).arrange(RIGHT, buff=0.5)).arrange(
            DOWN, buff=0.3
        )
        ltp_visual.move_to(0.3 * DOWN)

        techniques_title = Text("Modern Techniques", font_size=20, weight=BOLD).set_color(BLUE)

        opto_icon = VGroup()
        light_box = Rectangle(
            width=0.2,
            height=0.13,
            fill_color=ORANGE,
            fill_opacity=0.8,
            stroke_width=0,
        )
        light_beam = Polygon(
            [0.05, 0, 0],
            [0.13, -0.13, 0],
            [0.13, 0, 0],
            [0.13, 0.13, 0],
            fill_color=ORANGE,
            fill_opacity=0.6,
            stroke_width=0,
        )
        opto_icon.add(light_box, light_beam)
        opto_text = Text("Optogenetics - light-controlled neurons", font_size=16)
        opto_text.next_to(opto_icon, RIGHT, buff=0.3)
        opto_group = VGroup(opto_icon, opto_text)

        spine_icon = VGroup()
        spine_center = Circle(radius=0.025, fill_color=RED, fill_opacity=1, stroke_width=0)
        spine_ring = Circle(radius=0.05, stroke_color=RED, stroke_width=1, fill_opacity=0)
        spine_ring1 = Circle(radius=0.1, stroke_color=RED, stroke_width=0.5, fill_opacity=0, stroke_opacity=0.3)
        spine_icon.add(spine_center, spine_ring, spine_ring1)
        spine_text = Text("Dendritic spine: synapses/engram formation", font_size=16)
        spine_text.next_to(spine_icon, RIGHT, buff=0.3)
        spine_group = VGroup(spine_icon, spine_text)

        engram_icon = VGroup()
        engram_base = Rectangle(
            width=0.2,
            height=0.1,
            fill_color=PURPLE,
            fill_opacity=0.6,
            stroke_width=0,
        )
        engram_top = Rectangle(
            width=0.1,
            height=0.15,
            fill_color=PURPLE,
            fill_opacity=0.8,
            stroke_width=0,
        )
        engram_top.move_to(0.05 * UP)
        engram_icon.add(engram_base, engram_top)
        engram_text = Text("Engram manipulation (delete or add memories)", font_size=16)
        engram_text.next_to(engram_icon, RIGHT, buff=0.3)
        engram_group = VGroup(engram_icon, engram_text)

        techniques_list = VGroup(opto_group, spine_group, engram_group).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        techniques = VGroup(techniques_title, techniques_list).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        techniques.move_to(4.7 * RIGHT + 1.1 * DOWN)

        transfer_box = RoundedRectangle(
            width=5,
            height=1.5,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        transfer_title = Text("Transfer of Learning", font_size=18, weight=BOLD).set_color(BLUE)
        transfer_text = VGroup(
            Text("Could these neural mechanisms enable knowledge transfer between related ", font_size=14).set_color(
                GREY_A
            ),
            Text("tasks and contexts? This could be useful in cells regeneration, i.e.,", font_size=14).set_color(
                GREY_A
            ),
            Text("Growing Neural Cellular Automata", font_size=14).set_color(ORANGE),
            Text("(https://distill.pub/2020/growing-ca/.)", font_size=14).set_color(BLUE_B),
        ).arrange(DOWN, buff=0.1)
        transfer_content = VGroup(transfer_title, transfer_text).arrange(DOWN, buff=0.15)
        transfer_content.move_to(transfer_box)
        transfer_group = VGroup(transfer_box, transfer_content)
        transfer_group.move_to(2.6 * DOWN)

        slide5 = VGroup(
            slide5_title,
            ap_visual,
            molecular_visual,
            components,
            ltp_visual,
            techniques,
            transfer_group,
        )

        # Slide 6: Computational Principles
        slide6_title = Text("Computational Principles", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide6_title.move_to(3 * UP)

        challenge_box = RoundedRectangle(
            width=4,
            height=0.7,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        challenge_text = VGroup(
            Text("Brain's Challenge", font_size=14, weight=BOLD).set_color(BLUE),
            Text("Extract meaningful signals from noisy input", font_size=12).set_color(GREY_A),
        ).arrange(DOWN, buff=0.1)
        challenge_text.move_to(challenge_box)
        challenge_group = VGroup(challenge_box, challenge_text)
        challenge_group.move_to(3.5 * RIGHT + 2.2 * UP)

        arch_title = Text("Neural Computation Architecture", font_size=18, weight=BOLD).set_color(BLUE)
        arch_subtitle = Text("Signal Processing Through Non-linear Conditional Networks", font_size=14).set_color(
            GREY_A
        )
        arch_header = VGroup(arch_title, arch_subtitle).arrange(DOWN, buff=0.03)
        arch_header.move_to(2.5 * LEFT + 1.8 * UP)

        arch_container = RoundedRectangle(
            width=6,
            height=3.5,
            corner_radius=0.1,
            fill_opacity=0,
            stroke_color="#324462",
            stroke_width=1,
        )
        arch_container.move_to(2.5 * LEFT + 0.36 * UP)

        input_title = VGroup(
            Text("Sensory Input", font_size=14).set_color(BLUE), Text("Raw data", font_size=12).set_color(GREY_A)
        ).arrange(DOWN, buff=0.05)
        input_title.move_to(4.5 * LEFT + 1.2 * UP)

        input_nodes = VGroup()
        signal_configs = [
            ("S3", 0.4, 1, "Weak"),
            ("S2", 0.6, 1.5, "Medium"),
            ("S1", 0.8, 2, "Strong"),
        ]

        for i, (label, opacity, swidth, strength) in enumerate(signal_configs):
            node = Circle(
                radius=0.15,
                fill_color=BLUE,
                fill_opacity=opacity,
                stroke_color=BLUE,
                stroke_width=swidth,
            )
            text = Text(label, font_size=14).set_color(WHITE)
            text.move_to(node)
            strength_label = Text(strength, font_size=12).set_color(BLUE_B)
            strength_label.next_to(node, LEFT, buff=0.3)

            node_group = VGroup(node, text, strength_label)
            node_group.shift(4.5 * LEFT + (i - 1) * 0.5 * UP)
            input_nodes.add(node_group)

        noise_node = Circle(radius=0.15, fill_color=GREY_B, fill_opacity=0.3, stroke_color=GREY_B, stroke_width=0.5)
        noise_text = Text("N", font_size=14).set_color(WHITE)
        noise_text.move_to(noise_node)
        noise_label = Text("Noise", font_size=12).set_color(GREY_C)
        noise_label.next_to(noise_node, LEFT, buff=0.3)
        noise_input = VGroup(noise_node, noise_text, noise_label)
        noise_input.move_to(4.8 * LEFT + DOWN)

        self.signal_nodes_6 = input_nodes
        self.noise_node_6 = noise_input

        input_layer = VGroup(input_title, input_nodes, noise_input)

        nonlinear_header = VGroup(
            Text("Non-Linear Transform", font_size=14).set_color(BLUE),
            Text("Feature Extraction", font_size=12).set_color(GREY_A),
        ).arrange(DOWN, buff=0.05)
        nonlinear_header.move_to(3 * LEFT + 1.2 * UP)

        activations = VGroup()

        for i, wave_type in enumerate(["relu", "sigmoid", "tanh"]):
            wave = VMobject()
            if wave_type == "relu":
                wave.set_points_as_corners([[-0.2, 0, 0], [-0.1, 0, 0.05], [0, 0, 0], [0.1, -0.15, 0], [0.2, -0.15, 0]])
                wave.set_stroke(YELLOW, width=1.5)
            elif wave_type == "sigmoid":
                wave.set_points_smoothly([[-0.2, 0.1, 0], [-0.1, 0.05, 0], [0, 0, 0], [0.1, -0.05, 0], [0.2, -0.1, 0]])
                wave.set_stroke(YELLOW, width=1.5)
            else:  # tanh
                wave.set_points_smoothly([[-0.2, 0, 0], [-0.1, 0.05, 0], [0, 0, 0], [0.1, -0.05, 0], [0.2, 0, 0]])
                wave.set_stroke(YELLOW, width=1.5)

            wave.shift(3 * LEFT + (i - 1) * 0.5 * UP)
            activations.add(wave)

        nonlinear_nodes = VGroup()
        for i in range(3):
            node = Circle(radius=0.15, fill_color=BLUE, fill_opacity=0.8, stroke_width=0)
            node.shift(3 * LEFT + (i - 1) * 0.5 * UP)
            nonlinear_nodes.add(node)

        self.process_nodes_6 = nonlinear_nodes

        gating_title = VGroup(
            Text("Conditional Gating", font_size=14).set_color(BLUE),
            Text("Context-Dependent", font_size=12).set_color(GREY_A),
        ).arrange(DOWN, buff=0.05)
        gating_title.move_to(1.5 * LEFT + 1.2 * UP)

        gates = VGroup()

        gate1_bg = RoundedRectangle(
            width=0.6, height=0.35, corner_radius=0.05, fill_color=BLUE, fill_opacity=0.3, stroke_width=0
        )
        gate1_arrow = VMobject()
        gate1_arrow.set_points_as_corners([[-0.2, 0.1, 0], [-0.05, 0, 0], [-0.2, -0.1, 0], [-0.2, 0.1, 0]])
        gate1_arrow.set_fill(BLUE, opacity=1)
        gate1_node = Circle(radius=0.12, fill_color=BLUE, fill_opacity=0.9, stroke_width=0)
        gate1_check = Text("✓", font_size=12).set_color(WHITE)
        gate1_check.move_to(gate1_node, RIGHT)
        gate1_label = Text("Open", font_size=14).set_color(BLUE)
        gate1_label.next_to(gate1_bg, RIGHT, buff=0.2)
        gate1_node.move_to(0.12 * RIGHT)
        gate1 = VGroup(gate1_bg, gate1_arrow, gate1_node, gate1_check, gate1_label)
        gate1.shift(1.5 * LEFT + 0.5 * UP)
        gates.add(gate1)

        gate2_bg = RoundedRectangle(
            width=0.6, height=0.35, corner_radius=0.05, fill_color=BLUE, fill_opacity=0.2, stroke_width=0
        )
        gate2_arrow = VMobject()
        gate2_arrow.set_points_as_corners([[-0.2, 0.1, 0], [-0.05, 0, 0], [-0.2, -0.1, 0], [-0.2, 0.1, 0]])
        gate2_arrow.set_fill(BLUE, opacity=0.6)
        gate2_node = Circle(radius=0.12, fill_color=BLUE, fill_opacity=0.6, stroke_width=0)
        gate2_tilde = Text("~", font_size=12).set_color(WHITE)
        gate2_tilde.move_to(gate2_node, RIGHT)
        gate2_label = Text("Partial", font_size=14).set_color(BLUE)
        gate2_label.next_to(gate2_bg, RIGHT, buff=0.2)
        gate2_node.move_to(0.12 * RIGHT)
        gate2 = VGroup(gate2_bg, gate2_arrow, gate2_node, gate2_tilde, gate2_label)
        gate2.shift(1.5 * LEFT)
        gates.add(gate2)

        gate3_bg = RoundedRectangle(
            width=0.6, height=0.35, corner_radius=0.05, fill_color=RED, fill_opacity=0.8, stroke_width=0
        )
        gate3_cross = VGroup(
            Line(start=-0.15 * UR, end=0.15 * DL, fill_color=RED_A, stroke_width=2),
            Line(start=-0.15 * UL, end=0.15 * DR, fill_color=RED_A, stroke_width=2),
        )
        gate3_label = Text("Blocked", font_size=14).set_color(RED)
        gate3_label.next_to(gate3_bg, RIGHT, buff=0.2)
        gate3 = VGroup(gate3_bg, gate3_cross, gate3_label)
        gate3.shift(1.5 * LEFT + 0.5 * DOWN)
        gates.add(gate3)

        self.gates_6 = gates

        output_title = VGroup(
            Text("Output", font_size=14).set_color(BLUE),
            Text("Clean Signal", font_size=12).set_color(GREY_A),
        ).arrange(DOWN, buff=0.05)
        output_title.move_to(0.1 * LEFT + 1.2 * UP)

        output_node = Circle(
            radius=0.25,
            fill_color=BLUE_D,
            fill_opacity=0.9,
            stroke_color=BLUE_D,
            stroke_width=2,
        )
        output_text = Text("OUT", font_size=12, weight=BOLD).set_color(WHITE)
        output_text.move_to(output_node)
        output_layer = VGroup(output_node, output_text)
        output_layer.move_to(0.3 * LEFT * 0.2 * UP)

        self.output_node_6 = output_layer

        connections = VGroup()
        cwidths = [(0.4, 1), (1.5, 0.6), (2, 0.8)]
        for i, (sw, opacity) in enumerate(cwidths):
            narrow = Line(
                input_nodes[i].get_right(),
                nonlinear_nodes[i].get_left(),
                stroke_color=BLUE,
                stroke_width=sw,
                stroke_opacity=opacity,
            )
            connections.add(narrow)

        noise_line = DashedVMobject(
            Line(
                noise_input.get_right(),
                nonlinear_nodes[0].get_left(),
                stroke_color=WHITE,
                stroke_width=1,
                stroke_opacity=0.4,
            ),
            num_dashes=8,
        )
        connections.add(noise_line)

        for i in range(1, 3):
            line = Line(
                nonlinear_nodes[-i].get_right(),
                gates[i - 1].get_left(),
                stroke_color=BLUE,
                stroke_width=2 - i * 0.5,
                stroke_opacity=0.8 - i * 0.2,
            )
            connections.add(line)

        blocked_line = Line(
            nonlinear_nodes[0].get_right(),
            gates[2].get_left(),
            stroke_color=WHITE,
            stroke_width=0.5,
            stroke_opacity=0.6,
        )
        connections.add(blocked_line)

        for i in range(2):
            line = Line(
                gates[i][0].get_right(),
                output_layer.get_left() + (0.1 - i * 0.2) * UP,
                stroke_color=BLUE,
                stroke_width=2 - i * 0.5,
                stroke_opacity=0.9 - i * 0.3,
            )
            connections.add(line)

        self.signal_pulses_6 = VGroup()
        for i, (color, opacity) in enumerate([(BLUE, 0.9), (BLUE, 0.6), (BLUE, 0.3)]):
            pulse = Circle(radius=0.04, fill_color=color, fill_opacity=opacity, stroke_width=0)
            pulse.move_to(input_nodes[i].get_center())
            pulse.set_opacity(0)
            self.signal_pulses_6.add(pulse)

        network_visual = VGroup(
            arch_header,
            arch_container,
            input_layer,
            nonlinear_header,
            nonlinear_nodes,
            activations,
            output_layer,
            connections,
            output_title,
            gating_title,
            gates,
            self.signal_pulses_6,
        ).move_to(3 * LEFT + 0.8 * UP)

        am_box = RoundedRectangle(
            width=3.5,
            height=2.2,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        am_title = Text("Attention = Memory", font_size=16, weight=BOLD).set_color(BLUE)
        am_title.move_to(am_box.get_top() + 0.3 * DOWN)

        attention_label = Text("Attention", font_size=12).set_color("#FFA500")

        spotlight = VGroup()
        light_vectors = [(0.5, 0.3, 0.2), (0.35, 0.2, 0.3), (0.2, 0.12, 0.5), (0.1, 0.06, 0.9)]
        for i, (rx, ry, opacity) in enumerate(light_vectors):
            ellipse = Ellipse(width=2 * rx, height=2.0 * ry, fill_color="#FFA500", fill_opacity=opacity, stroke_width=0)
            spotlight.add(ellipse)

        selected_dots = VGroup()
        for pos in [(-0.15, 0), (0, -0.05), (0.15, 0)]:
            dot = Circle(radius=0.04, fill_color=WHITE, fill_opacity=1, stroke_width=0)
            dot.shift(pos[0] * RIGHT + pos[1] * UP)
            selected_dots.add(dot)

        attention_visual = VGroup(attention_label, VGroup(spotlight, selected_dots))
        attention_visual.arrange(DOWN, buff=0.2)
        attention_visual.shift(0.8 * LEFT)

        transform_arrow = Arrow(
            start=1 * LEFT,
            end=0.2 * RIGHT,
            color=WHITE,
            stroke_width=0,
        )

        memory_label = Text("Memory", font_size=12).set_color("#22c55e")

        encoding = VGroup()
        for i, (size, opacity) in enumerate([(0.75, 0.15), (0.6, 0.3), (0.45, 0.5), (0.3, 0.8)]):
            rect = RoundedRectangle(
                width=size,
                height=size * 0.67,
                corner_radius=0.02,
                fill_color="#22c55e",
                fill_opacity=opacity,
                stroke_width=0,
            )
            encoding.add(rect)

        stored_dots = VGroup()
        for pos in [(-0.06, 0), (0, -0.02), (0.06, 0)]:
            dot = Circle(radius=0.03, fill_color=WHITE, fill_opacity=1, stroke_width=0)
            dot.shift(pos[0] * RIGHT + pos[1] * UP)
            stored_dots.add(dot)

        memory_visual = VGroup(memory_label, VGroup(encoding, stored_dots))
        memory_visual.arrange(DOWN, buff=0.2)
        memory_visual.shift(0.8 * RIGHT)

        am_desc = VGroup(
            Text("Attended information", font_size=14).set_color(GREY_A),
            Text("becomes encoded memory", font_size=14).set_color(GREY_A),
        ).arrange(DOWN, buff=0.05)
        am_desc.move_to(am_box.get_bottom() + 0.3 * UP)

        am_content = VGroup(attention_visual, transform_arrow, memory_visual)
        am_content.arrange(RIGHT, buff=0.3)
        am_content.move_to(am_box.get_center() + 0.1 * DOWN)

        am_visualization = VGroup(am_box, am_title, am_content, am_desc)
        am_visualization.move_to(2 * RIGHT + 0.2 * UP)

        principles_box = RoundedRectangle(
            width=4,
            height=2.1,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        principles_title = Text("Key Computational Principles", font_size=18, weight=BOLD).set_color(BLUE)
        principles_title.move_to(principles_box.get_top() + 0.25 * DOWN)

        principles_content = VGroup(
            VGroup(
                Text("1. Signal vs Noise Discrimination", font_size=16).set_color(WHITE),
                Text("__ Complex non-linear filters extract signals", font_size=14).set_color(GREY_A),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.05),
            VGroup(
                Text("2. Conditional Connections", font_size=16).set_color(WHITE),
                Text("__ Context-dependent gating mechanisms", font_size=14).set_color(GREY_A),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.05),
            VGroup(
                Text("3. Distributed Processing", font_size=16).set_color(WHITE),
                Text("__ No single location, network-wide computation", font_size=14).set_color(GREY_A),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.05),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        principles_content.move_to(principles_box.get_center() + 0.1 * DOWN)

        principles_group = VGroup(principles_box, principles_title, principles_content)
        principles_group.move_to(3.5 * RIGHT + 2.3 * DOWN)

        multi_box = RoundedRectangle(
            width=5,
            height=1.5,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        multi_title = Text("Multimodal Integration", font_size=14, weight=BOLD).set_color(BLUE)
        multi_title.move_to(multi_box.get_top() + 0.25 * DOWN)

        modalities = VGroup()
        modality_data = [("V", YELLOW, "Vision"), ("A", BLUE, "Sound"), ("T", GREEN, "Touch"), ("S", RED, "Smell")]

        for i, (letter, color, label) in enumerate(modality_data):
            circle = Circle(radius=0.18, fill_color=color, fill_opacity=0.8, stroke_width=0)
            text = Text(letter, font_size=12, weight=BOLD).set_color(WHITE if letter != "V" else BLACK)
            text.move_to(circle)
            label_text = Text(label, font_size=10).set_color(color)
            label_text.next_to(circle, DOWN, buff=0.1)

            modality = VGroup(circle, text, label_text)
            modality.shift(i * 0.9 * RIGHT)
            modalities.add(modality)

        modalities.shift(1.5 * LEFT)

        int_arrows = VGroup()
        for i in range(3):
            arrow = Line(
                modalities[i].get_right() + 0.1 * UP,
                modalities[i + 1].get_left() + 0.1 * UP,
                stroke_color="#324462",
                stroke_width=2,
            )
            int_arrows.add(arrow)

        final_arrow = Arrow(
            modalities[-1].get_right() + 0.1 * UP,
            modalities[-1].get_right() + 1 * RIGHT + 0.1 * UP,
            fill_color="#324462",
            stroke_width=0,
        )

        unified = Circle(
            radius=0.25,
            fill_color=PURPLE_B,
            fill_opacity=0.9,
            stroke_color=PURPLE_B,
            stroke_width=2,
        )
        integral = Text("∫", font_size=18, weight=BOLD).set_color(WHITE)
        integral.move_to(unified)
        unified_label = Text("Unified", font_size=10).set_color(PURPLE_B)
        unified_label.next_to(unified, DOWN, buff=0.1)
        unified_output = VGroup(unified, integral, unified_label)
        unified_output.shift(1.5 * RIGHT + 0.1 * DOWN)

        multi_content = VGroup(VGroup(modalities, int_arrows, final_arrow), unified_output).arrange(RIGHT, buff=0.15)
        multi_content.move_to(multi_box.get_center() + 0.1 * DOWN)

        multimodal_group = VGroup(multi_box, multi_title, multi_content)
        multimodal_group.move_to(3 * LEFT + 2 * DOWN)

        slide6 = VGroup(
            slide6_title,
            challenge_group,
            network_visual,
            am_visualization,
            principles_group,
            multimodal_group,
        )

        slide7_title = Text("Modern Understanding", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide7_title.move_to(3.2 * UP)

        consensus_box = RoundedRectangle(
            width=5,
            height=3.8,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1.5,
        )
        consensus_title = Text("Current Consensus", font_size=20, weight=BOLD).set_color(BLUE)
        consensus_title.move_to(consensus_box.get_top() + 0.3 * DOWN)

        # Enhanced visual icons for each consensus point
        # Hippocampus icon (more detailed)
        hippo_icon = VGroup()
        hippo_shape = VMobject()
        hippo_shape.set_points_smoothly(
            [
                [-0.2, 0, 0],
                [-0.15, 0.08, 0],
                [-0.1, 0.1, 0],
                [0, 0.12, 0],
                [0.1, 0.08, 0],
                [0.15, 0, 0],
                [0.18, -0.08, 0],
                [0.15, -0.12, 0],
                [0.1, -0.15, 0],
                [0, -0.15, 0],
                [-0.1, -0.12, 0],
                [-0.15, -0.08, 0],
                [-0.2, 0, 0],
            ]
        )
        hippo_shape.set_fill(PURPLE_D, opacity=0.8)
        hippo_shape.set_stroke(PURPLE_D, width=2)

        # Multiple gateway arrows showing bidirectional flow
        gateway_arrows = VGroup()
        for angle in [PI / 6, 0, -PI / 6]:
            arrow_in = Arrow(
                start=hippo_shape.get_center() + 0.35 * np.array([np.cos(angle + PI), np.sin(angle + PI), 0]),
                end=hippo_shape.get_center() + 0.2 * np.array([np.cos(angle + PI), np.sin(angle + PI), 0]),
                fill_color="#4a5568",
                stroke_width=0,
                buff=0,
            )
            arrow_out = Arrow(
                start=hippo_shape.get_center() + 0.2 * np.array([np.cos(angle), np.sin(angle), 0]),
                end=hippo_shape.get_center() + 0.35 * np.array([np.cos(angle), np.sin(angle), 0]),
                fill_color="#4a5568",
                stroke_width=0,
                buff=0,
            )
            gateway_arrows.add(arrow_in, arrow_out)

        hippo_icon.add(hippo_shape, gateway_arrows)
        hippo_icon.scale(0.7)

        # Enhanced multimodal icon with more modalities
        multimodal_icon = VGroup()
        modal_center = Circle(radius=0.08, fill_color=WHITE, fill_opacity=0.9, stroke_width=0)
        modalities = []
        modal_data = [
            (UP * 0.18, YELLOW, "P"),  # Place
            (UR * 0.15, BLUE, "T"),  # Time
            (RIGHT * 0.18, GREEN, "S"),  # Smell
            (DR * 0.15, ORANGE, "L"),  # Light
            (DOWN * 0.18, PURPLE, "E"),  # Emotion
            (DL * 0.15, RED, "C"),  # Context
        ]
        for pos, color, letter in modal_data:
            dot = Circle(radius=0.07, fill_color=color, fill_opacity=0.8, stroke_width=0)
            dot.move_to(pos)
            label = Text(letter, font_size=8, weight=BOLD).set_color(WHITE if letter not in ["L", "P"] else BLACK)
            label.move_to(dot)
            modalities.append(VGroup(dot, label))

        # Add connecting lines with varying opacity based on connection strength
        for i, mod in enumerate(modalities):
            line = Line(
                modal_center.get_center(),
                mod[0].get_center(),
                stroke_color="#4a5568",
                stroke_width=1.5,
                stroke_opacity=0.3 + (i % 2) * 0.2,
            )
            multimodal_icon.add(line)

        multimodal_icon.add(modal_center, *modalities)

        # Enhanced network icon showing hierarchy
        network_icon = VGroup()
        # Core nodes
        core_nodes = []
        for i in range(3):
            angle = i * TAU / 3
            pos = 0.1 * np.array([np.cos(angle), np.sin(angle), 0])
            node = Circle(radius=0.05, fill_color="#2563eb", fill_opacity=1, stroke_width=0)
            node.move_to(pos)
            core_nodes.append(node)
            network_icon.add(node)

        # Peripheral nodes
        peripheral_nodes = []
        for i in range(6):
            angle = i * TAU / 6
            pos = 0.2 * np.array([np.cos(angle), np.sin(angle), 0])
            node = Circle(radius=0.03, fill_color="#60a5fa", fill_opacity=0.7, stroke_width=0)
            node.move_to(pos)
            peripheral_nodes.append(node)
            network_icon.add(node)

        # Add hierarchical connections
        for core in core_nodes:
            for periph in peripheral_nodes:
                if np.linalg.norm(core.get_center() - periph.get_center()) < 0.15:
                    line = Line(
                        core.get_center(),
                        periph.get_center(),
                        stroke_color="#4a9eff",
                        stroke_width=1,
                        stroke_opacity=0.5,
                    )
                    network_icon.add(line)

        # Core-to-core connections
        for i in range(3):
            for j in range(i + 1, 3):
                line = Line(
                    core_nodes[i].get_center(),
                    core_nodes[j].get_center(),
                    stroke_color="#1e40af",
                    stroke_width=1.5,
                    stroke_opacity=0.7,
                )
                network_icon.add(line)

        # Enhanced transfer icon with bidirectional learning
        transfer_icon = VGroup()
        source_rect = RoundedRectangle(
            width=0.11, height=0.12, corner_radius=0.02, fill_color=GREEN, fill_opacity=0.8, stroke_width=0
        )
        target_rect = source_rect.copy().set_fill(BLUE, opacity=0.8)
        target_rect.shift(0.35 * RIGHT)

        # Bidirectional arrows
        transfer_arrow_top = Arrow(
            start=source_rect.get_right() + 0.03 * UP,
            end=target_rect.get_left() + 0.03 * UP,
            fill_color="#4a5568",
            stroke_width=0,
            buff=0.02,
        )
        transfer_arrow_bottom = Arrow(
            start=target_rect.get_left() + 0.03 * DOWN,
            end=source_rect.get_right() + 0.03 * DOWN,
            fill_color="#4a5568",
            stroke_width=0,
            buff=0.02,
        )
        transfer_icon.add(source_rect, transfer_arrow_top, transfer_arrow_bottom, target_rect)

        # New icon: Consolidation process
        consolidation_icon = VGroup()
        # Short-term memory (dashed circle)
        stm_circle = DashedVMobject(Circle(radius=0.08, stroke_color=YELLOW, stroke_width=1.5), num_dashes=8)
        # Long-term memory (solid circle)
        ltm_circle = Circle(radius=0.08, fill_color=GREEN, fill_opacity=0.8, stroke_width=0)
        ltm_circle.shift(0.25 * RIGHT)
        # Sleep/time arrow
        sleep_arrow = CurvedArrow(
            start_point=stm_circle.get_right(), end_point=ltm_circle.get_left(), angle=-TAU / 8, color="#4a5568"
        )
        sleep_arrow.scale(0.6)
        sleep_label = Text("z", font_size=8, slant=ITALIC).set_color(BLUE_B)
        sleep_label.next_to(sleep_arrow, UP, buff=0.02)
        consolidation_icon.add(stm_circle, sleep_arrow, sleep_label, ltm_circle)

        consensus_points = VGroup(
            VGroup(hippo_icon, Text("Hippocampus: encoder & gateway", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(
                multimodal_icon,
                VGroup(
                    Text("Memories are multimodal & contextual", font_size=15).set_color(WHITE),
                    VGroup(Text("Place, time, smell, light, emotion, context", font_size=13).set_color(BLUE_D)).arrange(
                        RIGHT
                    ),
                ).arrange(DOWN, buff=0.03),
            ).arrange(RIGHT, buff=0.3),
            VGroup(network_icon, Text("Hierarchical distributed networks", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(transfer_icon, Text("Bidirectional transfer of learning", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(consolidation_icon, Text("Sleep-dependent consolidation", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        consensus_points.move_to(consensus_box.get_center() + 0.2 * DOWN)

        consensus_group = VGroup(consensus_box, consensus_title, consensus_points)
        consensus_group.move_to(3.2 * LEFT + 1 * UP)

        # Cutting-edge Research Section (Enhanced)
        research_box = RoundedRectangle(
            width=5,
            height=3.8,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1.5,
        )
        research_title = Text("Cutting-edge Research", font_size=20, weight=BOLD).set_color(BLUE)
        research_title.move_to(research_box.get_top() + 0.3 * DOWN)

        # Enhanced false memory icon
        false_mem_icon = VGroup()
        real_memory = Square(side_length=0.2, fill_color=BLUE, fill_opacity=0.6, stroke_width=0)
        false_memory = Square(side_length=0.2, fill_color=RED, fill_opacity=0.8, stroke_width=0)
        false_memory.shift(0.1 * RIGHT + 0.1 * DOWN)
        # DNA strand to show molecular manipulation
        dna_strand = VMobject()
        dna_strand.set_points_smoothly(
            [[-0.05, -0.15, 0], [-0.03, -0.12, 0], [0, -0.1, 0], [0.03, -0.08, 0], [0.05, -0.05, 0]]
        )
        dna_strand.set_stroke(PURPLE, width=1.5)
        plus_sign = Text("+", font_size=12, weight=BOLD).set_color(WHITE)
        plus_sign.move_to(false_memory.get_center())
        false_mem_icon.add(real_memory, false_memory, plus_sign, dna_strand)

        # Enhanced engram erasing icon with precision
        erase_icon = VGroup()
        # Multiple engram cells
        engram_cluster = VGroup()
        for i, pos in enumerate([(0, 0), (-0.08, -0.05), (0.08, -0.05)]):
            engram = Circle(
                radius=0.06 if i == 0 else 0.04, fill_color=PURPLE, fill_opacity=0.8 if i == 0 else 0.5, stroke_width=0
            )
            engram.shift(pos[0] * RIGHT + pos[1] * UP)
            engram_cluster.add(engram)

        # Laser beam for optogenetic erasure
        laser_beam = VGroup()
        beam_source = Rectangle(width=0.08, height=0.04, fill_color=YELLOW, fill_opacity=1, stroke_width=0)
        beam_source.shift(0.15 * UR)
        beam = Polygon(
            beam_source.get_bottom(),
            engram_cluster[0].get_center() + 0.02 * DL,
            engram_cluster[0].get_center() + 0.02 * DR,
            fill_color=YELLOW,
            fill_opacity=0.6,
            stroke_width=0,
        )
        laser_beam.add(beam_source, beam)

        # Fade effect on targeted engram
        fade_circle = Circle(radius=0.06, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5, fill_opacity=0)
        fade_circle.move_to(engram_cluster[0].get_center())

        erase_icon.add(engram_cluster, laser_beam, fade_circle)

        # Enhanced manipulation icon with neural pathway control
        manip_icon = VGroup()
        # Brain outline with regions
        brain_base = Ellipse(width=0.3, height=0.2, fill_color="#3f567c", fill_opacity=0.6, stroke_width=0)

        # Neural pathways
        pathways = VGroup()
        for angle in [-PI / 6, 0, PI / 6]:
            path = Arc(
                start_angle=angle - PI / 12,
                angle=PI / 6,
                radius=0.12,
                stroke_color="#60a5fa",
                stroke_width=1,
                stroke_opacity=0.5,
            )
            path.move_to(brain_base.get_center())
            pathways.add(path)

        # Control interface
        control_knobs = VGroup()
        colors = [RED, GREEN, BLUE]
        positions = [-0.08, 0, 0.08]
        values = [0.3, 0.8, 0.5]  # Different "settings"

        for i, (pos, color, value) in enumerate(zip(positions, colors, values)):
            # Knob base
            knob_base = Rectangle(width=0.02, height=0.08, fill_color=GREY_B, fill_opacity=0.3, stroke_width=0)
            knob_base.shift(pos * RIGHT)

            # Knob slider
            knob = Circle(radius=0.025, fill_color=color, fill_opacity=0.9, stroke_width=0)
            knob.move_to(knob_base.get_bottom() + value * 0.08 * UP)

            control_knobs.add(knob_base, knob)

        manip_icon.add(brain_base, pathways, control_knobs)

        # New research: Prosthetic memory systems
        prosthetic_icon = VGroup()
        # Brain
        brain = Circle(radius=0.08, fill_color="#3f567c", fill_opacity=0.6, stroke_width=0)
        # Chip
        chip = Rectangle(width=0.1, height=0.08, fill_color="#10b981", fill_opacity=0.8, stroke_width=0)
        chip.shift(0.2 * RIGHT)
        # Connection
        connection = Line(brain.get_right(), chip.get_left(), stroke_color="#10b981", stroke_width=1.5)
        # Data flow dots
        for i in range(3):
            dot = Circle(radius=0.01, fill_color="#10b981", fill_opacity=0.6 - i * 0.2, stroke_width=0)
            dot.move_to(connection.point_from_proportion(0.3 + i * 0.2))
            prosthetic_icon.add(dot)

        prosthetic_icon.add(brain, connection, chip)

        # New research: Memory prediction
        prediction_icon = VGroup()
        # Past memory
        past = Circle(radius=0.05, fill_color=BLUE_B, fill_opacity=0.5, stroke_width=0)
        past.shift(0.15 * LEFT)
        # Present
        present = Circle(radius=0.06, fill_color=GREEN_B, fill_opacity=0.8, stroke_width=0)
        # Future (predicted)
        future = DashedVMobject(Circle(radius=0.05, stroke_color=ORANGE, stroke_width=1.5), num_dashes=6)
        future.shift(0.15 * RIGHT)
        # Arrows showing progression
        arrow1 = Arrow(
            past.get_right(),
            present.get_left(),
            fill_color="#4a5568",
            stroke_width=0,
            buff=0.01,
        )
        arrow2 = Arrow(
            present.get_right(),
            future.get_left(),
            fill_color="#4a5568",
            stroke_width=0,
            buff=0.01,
        )
        prediction_icon.add(past, arrow1, present, arrow2, future)
        prediction_icon.scale(0.9)

        research_points = VGroup(
            VGroup(
                false_mem_icon, Text("Molecular-level false memory implantation", font_size=15).set_color(WHITE)
            ).arrange(RIGHT, buff=0.3),
            VGroup(erase_icon, Text("Optogenetic engram targeting", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(manip_icon, Text("Neural pathway reprogramming", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(prosthetic_icon, Text("Brain-computer memory interfaces", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
            VGroup(prediction_icon, Text("Predictive memory modeling", font_size=15).set_color(WHITE)).arrange(
                RIGHT, buff=0.3
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        research_points.move_to(research_box.get_center() + 0.2 * DOWN)

        research_group = VGroup(research_box, research_title, research_points)
        research_group.move_to(3.2 * RIGHT + 1 * UP)

        # Enhanced Timeline with more detail
        timeline_title = Text("Evolution of Memory Understanding", font_size=18, weight=BOLD).set_color(BLUE)
        timeline_title.move_to(2.1 * DOWN)

        timeline_line = Line(
            start=5.5 * LEFT + 2.8 * DOWN, end=5.5 * RIGHT + 2.8 * DOWN, stroke_color="#4a5568", stroke_width=2
        )

        # Enhanced timeline points with breakthrough indicators
        timeline_points = VGroup()
        timeline_data = [
            (-4.5, "1920s", "K. Lashley", "Distributed", "Mass action principle", BLUE_B),
            (-2.7, "1950s", "W. Penfield", "Reconstruction", "Electrical stimulation", BLUE_B),
            (-0.9, "1970s", "J. O'Keefe", "Spatial maps", "Place cells discovery", BLUE_B),
            (0.9, "2000s", "S. Tonegawa", "Optogenetics", "Light-controlled neurons", BLUE_B),
            (2.7, "2010s", "S. Ramirez", "False memories", "Memory implantation", BLUE_B),
            (4.5, "2020s", "AI/Neural Networks", "Computation", "Unified theories", BLUE_B),
        ]

        for x, decade, name, concept, breakthrough, color in timeline_data:
            # Main point
            point = Circle(radius=0.06, fill_color=color, fill_opacity=1, stroke_width=0)
            point.move_to(x * RIGHT + 2.8 * DOWN)

            # Breakthrough indicator (star for major discoveries)
            if decade in ["1970s", "2000s", "2020s"]:
                star = Circle(radius=0.06, fill_color=ORANGE, fill_opacity=1, stroke_width=0)
                star.move_to(point.get_center() + 0.08 * UR)
                point = VGroup(point, star)

            decade_text = Text(decade, font_size=14).set_color(color)
            decade_text.next_to(point, UP, buff=0.15)

            name_text = Text(name, font_size=13, weight=BOLD).set_color(WHITE)
            name_text.next_to(point, DOWN, buff=0.1)

            concept_text = Text(concept, font_size=12).set_color(GREY_A)
            concept_text.next_to(name_text, DOWN, buff=0.05)

            # Breakthrough description (smaller, italics)
            breakthrough_text = Text(breakthrough, font_size=10, slant=ITALIC).set_color(GREY_B)
            breakthrough_text.next_to(concept_text, DOWN, buff=0.03)

            timeline_points.add(VGroup(point, decade_text, name_text, concept_text, breakthrough_text))

        # Add connecting curves between related discoveries
        connections = VGroup()
        # Lashley to O'Keefe (distributed to spatial)
        curve1 = CurvedArrow(
            timeline_points[0][0].get_center() + 0.05 * UP,
            timeline_points[2][0].get_center() + 0.05 * UP,
            angle=-TAU / 8,
            color="#4a5568",
            stroke_width=1,
            stroke_opacity=0.3,
        )
        connections.add(curve1)

        # O'Keefe to AI/Neuro (spatial to computational)
        curve2 = CurvedArrow(
            timeline_points[2][0].get_center() + 0.05 * UP,
            timeline_points[5][0].get_center() + 0.05 * UP,
            angle=-TAU / 8,
            color="#4a5568",
            stroke_width=1,
            stroke_opacity=0.3,
        )
        connections.add(curve2)

        timeline = VGroup(timeline_title, timeline_line, connections, timeline_points)

        # Key insight box at the bottom
        insight_box = RoundedRectangle(
            width=8,
            height=0.6,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.9,
            stroke_color="#324462",
            stroke_width=1,
        )
        insight_text = VGroup(
            Text(
                "Memory research has evolved from localization debates to understanding memory as a", font_size=14
            ).set_color(WHITE),
            Text(
                "dynamic, computational process involving molecular mechanisms, neural networks, and information theory",
                font_size=14,
            ).set_color(WHITE),
        ).arrange(DOWN, buff=0.05)
        insight_text.move_to(insight_box)
        insight_group = VGroup(insight_box, insight_text)
        insight_group.move_to(1.5 * DOWN)

        # Animated elements for start_slide_animations
        self.consensus_icons_7 = [hippo_icon, multimodal_icon, network_icon, transfer_icon, consolidation_icon]
        self.research_icons_7 = [false_mem_icon, erase_icon, manip_icon, prosthetic_icon, prediction_icon]
        self.timeline_points_7 = timeline_points

        slide7 = VGroup(slide7_title, consensus_group, research_group, timeline, insight_group)

        # Slide 8: Implications for AI
        slide8_title = Text("Implications for AI & Computing", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide8_title.move_to(3.2 * UP)

        lessons_box = RoundedRectangle(
            width=3.5,
            height=2.5,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.6,
            stroke_color="#324462",
            stroke_width=2,
        )
        lessons_title = Text("Biological Lessons", font_size=22, weight=BOLD).set_color(GOLD)
        lessons_title.move_to(lessons_box.get_top() + 0.3 * DOWN)

        lesson_items = VGroup()
        lesson_data = [
            ("1", BLUE_D, "Distributed representations"),
            ("2", ORANGE, "Attention = Memory encoding"),
            ("3", RED, "Content-addressable storage"),
            ("4", "#324462", "Dynamic reconstruction"),
            ("5", BLUE_B, "Hebbian learning principles"),
        ]

        for i, (num, color, text) in enumerate(lesson_data):
            icon = Circle(radius=0.1, fill_color=color, fill_opacity=0.8, stroke_width=0)
            lesson_text = Text(text, font_size=16).set_color(WHITE)

            lesson_item = VGroup(icon, lesson_text).arrange(RIGHT, buff=0.1)
            lesson_items.add(lesson_item)

        lesson_items.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lesson_items.move_to(lessons_box.get_center() + 0.2 * DOWN)

        lessons_group = VGroup(lessons_box, lessons_title, lesson_items)
        lessons_group.move_to(0.6 * LEFT + 0.8 * UP)

        transformer_box = RoundedRectangle(
            width=3.5,
            height=5,
            corner_radius=0.1,
            fill_opacity=0.8,
            stroke_width=0,
            fill_color=GREY_A,
        )

        transformer_title = Text("Transformer Architecture", font_size=20, weight=BOLD).set_color(BLUE)
        transformer_title.move_to(transformer_box.get_top() + 0.2 * UP)
        annotations = VGroup()
        mha_rect = RoundedRectangle(
            width=2.2,
            height=0.7,
            corner_radius=0.05,
            stroke_color=ORANGE,
            stroke_opacity=0.8,
            stroke_width=3.5,
        )

        dist_rect = RoundedRectangle(
            width=2.5,
            height=3.3,
            corner_radius=0.05,
            stroke_color=BLUE_D,
            stroke_opacity=0.8,
            stroke_width=3.5,
        )

        vkq_rect = RoundedRectangle(
            width=0.9,
            height=0.2,
            corner_radius=0.05,
            stroke_color=RED,
            stroke_opacity=0.8,
            stroke_width=3.5,
        )

        dyn_rect = RoundedRectangle(
            width=0.9,
            height=0.3,
            corner_radius=0.05,
            stroke_color="#324462",
            stroke_opacity=0.8,
            stroke_width=3.5,
        )

        try:
            transformer_image = ImageMobject("reslides/images/transformers.png")
            transformer_image.set_height(3.1)
            transformer_image.set_width(3.3)
            transformer_image.set_z_index(1)
            transformer_image.scale(1.4)

            image_placeholder = Rectangle(
                width=transformer_image.get_width(),
                height=transformer_image.get_height(),
                stroke_opacity=0,
                fill_opacity=0,
            )
            transformer_image.move_to(5 * LEFT + 0.17 * UP)
            image_placeholder.move_to(transformer_box)

            mha_rect.move_to(transformer_image.get_center() + 0.8 * DOWN + 0.03 * LEFT)
            dist_rect.move_to(transformer_image.get_center() + 0.1 * UP + 0.04 * LEFT)
            vkq_rect.move_to(transformer_image.get_center() + 0.1 * UP + 0.57 * RIGHT)
            dyn_rect.move_to(transformer_image.get_center() + 0.37 * UP + 0.57 * RIGHT)

            if not hasattr(self, "slide_images"):
                self.slide_images = {}
            self.slide_images[10] = [transformer_image]
            self.transformer_image = transformer_image

            annotations.set_z_index(2)
            annotations.add(mha_rect, dist_rect, vkq_rect, dyn_rect)
            if not hasattr(self, "slide_annotations"):
                self.slide_annotations = {}
            self.slide_annotations[10] = [annotations]
            self.timage_annotations = annotations

        except Exception as e:
            placeholder = Rectangle(
                width=3, height=2, fill_color=GREY_B, fill_opacity=0.3, stroke_color=GREY_A, stroke_width=1
            )
            placeholder_text = Text("Transformer\nArchitecture\nImage", font_size=16).set_color(GREY_A)
            placeholder_text.move_to(placeholder)
            image_placeholder = VGroup(placeholder, placeholder_text)
            image_placeholder.move_to(transformer_box.get_center() + 0.2 * UP)
            transformer_image = None

        transformer_feature_box = RoundedRectangle(
            width=3,
            height=2,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=2,
        )

        transformer_features = VGroup(
            Text("Key Features:", font_size=18, weight=BOLD).set_color(BLUE_D),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Self-attention mechanism", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Parallel processing", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Long-range dependencies", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D), Text("No explicit memory storage", font_size=16).set_color(GREY_A)
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        transformer_features.move_to(transformer_feature_box.get_center())

        transformer_content = VGroup(image_placeholder)
        transformer_content.move_to(transformer_box.get_center() + 0.1 * DOWN)

        transformer_group = VGroup(transformer_box, transformer_title, transformer_content)
        transformer_group.move_to(5 * LEFT + 0.3 * UP)

        transformer_feature_group = VGroup(transformer_feature_box, transformer_features)
        transformer_feature_group.move_to(1.5 * LEFT + 2.3 * DOWN)

        curved_arrows = VGroup()

        ta_arrow = CurvedArrow(
            start_point=transformer_box.get_bottom() + 0.08 * RIGHT,
            end_point=transformer_feature_box.get_left(),
            angle=TAU / 6,
            color=GREY_A,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        mha_arrow = CurvedArrow(
            start_point=mha_rect.get_top() + 0.08 * RIGHT,
            end_point=lesson_items[1][0].get_left(),
            angle=-TAU / 6,
            color=ORANGE,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        dist_arrow = CurvedArrow(
            start_point=dist_rect.get_right(),
            end_point=lesson_items[0][0].get_left(),
            angle=-TAU / 6,
            color=BLUE_D,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        vkq_arrow = CurvedArrow(
            start_point=vkq_rect.get_right(),
            end_point=lesson_items[2][0].get_left(),
            angle=-TAU / 6,
            color=RED,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        dyn_arrow = CurvedArrow(
            start_point=dyn_rect.get_right(),
            end_point=lesson_items[3][0].get_left(),
            angle=TAU / 6,
            color="#324462",
            stroke_width=3,
            stroke_opacity=0.8,
        )
        curved_arrows.add(ta_arrow, mha_arrow, dist_arrow, vkq_arrow, dyn_arrow)
        curved_arrows.set_z_index(2)
        if not hasattr(self, "slide_arrows"):
            self.slide_arrows = {}
        self.slide_arrows[10] = [curved_arrows]
        self.tc_arrows = curved_arrows

        hopfield_box = RoundedRectangle(
            width=3.5,
            height=3.7,
            corner_radius=0.1,
            fill_opacity=0,
            stroke_width=1,
            stroke_color="#324462",
        )
        hopfield_title = Text("Hopfield Network", font_size=20, weight=BOLD).set_color(BLUE)
        hopfield_title.move_to(hopfield_box.get_top() + 0.3 * DOWN)

        network = VGroup()

        nodes = VGroup()
        node_positions = []
        num_nodes = 6
        radius = 1

        for i in range(num_nodes):
            angle = i * TAU / num_nodes - PI / 2
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)

            node = Circle(radius=0.25, fill_color=ORANGE, fill_opacity=0.8, stroke_width=0)
            node.move_to([x, y, 0])
            node_text = Text(str(i + 1), font_size=16, weight=BOLD).set_color(BLACK)
            node_text.move_to(node)

            nodes.add(VGroup(node, node_text))
            node_positions.append([x, y, 0])

        connections = VGroup()
        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                start = node_positions[i]
                end = node_positions[j]

                connection = Line(start=start, end=end, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.3)

                mid_point = (np.array(start) + np.array(end)) / 2
                direction = np.array(end) - np.array(start)
                direction = direction / np.linalg.norm(direction)
                perpendicular = np.array([-direction[1], direction[0], 0]) * 0.1

                arrow1 = Arrow(
                    start=mid_point - direction * 0.1 + perpendicular,
                    end=mid_point + direction * 0.1 + perpendicular,
                    stroke_width=0,
                    fill_color=WHITE,
                    fill_opacity=0.5,
                    buff=0,
                ).scale(0.3)

                arrow2 = Arrow(
                    start=mid_point + direction * 0.1 - perpendicular,
                    end=mid_point - direction * 0.1 - perpendicular,
                    stroke_width=0,
                    fill_color=WHITE,
                    fill_opacity=0.5,
                    buff=0,
                ).scale(0.3)

                connections.add(connection, arrow1, arrow2)

        energy_eq = Text("E = -½Σᵢⱼwᵢⱼsᵢsⱼ + Σᵢθᵢsᵢ", font_size=12).set_color(ORANGE).scale(2.5)
        energy_eq.set_color(ORANGE)
        energy_eq.next_to(nodes, DOWN, buff=0.2)

        weight_matrix = Matrix(
            [["w_{ij}"]],
        ).scale(0.5)
        weight_matrix.set_color(ORANGE)
        weight_matrix.next_to(nodes[1], UP, buff=0.1)

        network.add(connections, nodes, energy_eq, weight_matrix)

        hopfield_features = VGroup(
            Text("Key Features:", font_size=14, weight=BOLD).set_color(ORANGE),
            Text("• Associative memory", font_size=12).set_color(GREY_A),
            Text("• Energy-based dynamics", font_size=12).set_color(GREY_A),
            Text("• Pattern completion", font_size=12).set_color(GREY_A),
            Text("• Hebbian weight updates", font_size=12).set_color(GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        hopfield_feature_box = RoundedRectangle(
            width=3,
            height=2,
            corner_radius=0.1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=2,
        )

        hopfield_features = VGroup(
            Text("Key Features:", font_size=18, weight=BOLD).set_color(BLUE_D),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Associative memory", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Energy-based learning", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Pattern completion", font_size=16).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D), Text("Hebbian weight updates", font_size=16).set_color(GREY_A)
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        hopfield_features.move_to(hopfield_feature_box.get_center())

        hopfield_group = VGroup(hopfield_box, network, hopfield_title)
        hopfield_group.move_to(4 * RIGHT + 1 * UP)

        hopfield_feature_group = VGroup(hopfield_feature_box, hopfield_features)
        hopfield_feature_group.move_to(4.5 * RIGHT + 2.3 * DOWN)
        hopf_arrow = CurvedArrow(
            start_point=hopfield_group.get_right(),
            end_point=hopfield_feature_group.get_top() + RIGHT * 1,
            angle=-TAU / 6,
            color=BLUE_D,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        hfhl_arrow = CurvedArrow(
            start_point=hopfield_group.get_left() + DOWN * 1.2,
            end_point=lesson_items[-1][0].get_bottom(),
            angle=-TAU / 6,
            color=BLUE_B,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        hopfield_arrows = VGroup(hopf_arrow, hfhl_arrow)

        slide8 = VGroup(
            slide8_title,
            transformer_group,
            lessons_group,
            transformer_feature_group,
            hopfield_group,
            hopfield_feature_group,
            hopfield_arrows,
        )

        slide8a_title = Text("What about other Computational Systems?", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide8a_title.move_to(3.2 * UP)

        ocs_box = RoundedRectangle(
            width=4,
            height=1.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=2,
        )
        cs_rect = RoundedRectangle(
            width=4.45,
            height=0.5,
            corner_radius=0.1,
            fill_opacity=0,
            stroke_color=ORANGE,
            stroke_width=1,
        )
        cs_rect.move_to(1.55 * RIGHT + 3.2 * UP)

        other_computational_sys = VGroup(
            Text("Simple Rule-Based Programs", font_size=22, weight=BOLD).set_color(BLUE_D),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Turing Machines", font_size=18).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
            VGroup(
                Dot(radius=0.05, fill_color=BLUE_D, fill_opacity=1),
                Text("Cellular Automata", font_size=18).set_color(GREY_A),
            ).arrange(RIGHT, buff=0.2, aligned_edge=LEFT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        other_computational_sys.move_to(ocs_box.get_center())

        ocs_group = VGroup(ocs_box, other_computational_sys)
        ocs_group.move_to(4.5 * LEFT + 0.5 * DOWN)

        cs_arrow = CurvedArrow(
            start_point=cs_rect.get_bottom(),
            end_point=ocs_group.get_right(),
            angle=-TAU / 6,
            stroke_color=ORANGE,
            stroke_width=2,
            stroke_opacity=0.8,
        )

        question_box = RoundedRectangle(
            width=8,
            height=1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_color="#324462",
            stroke_width=1,
        )
        question_text = VGroup(
            Text(
                "Can what we have learned from biological systems on memory dynamics be", font_size=20
            ).set_color(WHITE),
            Text(
                "encoded or discovered in programs like Turing machines and cellular automata?",
                font_size=20,
            ).set_color(WHITE),
        ).arrange(DOWN, buff=0.05)
        question_text.move_to(question_box)
        question_group = VGroup(question_box, question_text)
        question_group.move_to(2.5 * RIGHT + 1.5 * DOWN)

        slide8a = VGroup(slide8a_title, ocs_group, cs_rect, cs_arrow, question_group)

        slide8b_title = Text("Simple Programs as Models for Biological Evolution", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide8b_title.move_to(3.2 * UP)

        ca_box = RoundedRectangle(
            width=5.3,
            height=3.1,
            corner_radius=0.05,
            stroke_width=0,
            fill_opacity=0,
        )

        tm_box = RoundedRectangle(
            width=5.3,
            height=3.1,
            corner_radius=0.05,
            stroke_width=0,
            fill_opacity=0,
        )

        ca_image = ImageMobject("reslides/images/sw_ca.png")
        ca_image.set_height(3.1)
        ca_image.set_width(5.3)
        ca_image.set_z_index(1)
        ca_image.scale(1.4)

        ca_image_placeholder = Rectangle(
            width=ca_image.get_width(),
            height=ca_image.get_height(),
            stroke_opacity=0,
            fill_opacity=0,
        )
        ca_image.move_to(3 * LEFT + 0.8 * UP)
        ca_image_placeholder.move_to(ca_box)

        tm_image = ImageMobject("reslides/images/bma_tm.png")
        tm_image.set_height(3.1)
        tm_image.set_width(5.3)
        tm_image.set_z_index(1)
        tm_image.scale(1.4)

        tm_image_placeholder = Rectangle(
            width=tm_image.get_width(),
            height=tm_image.get_height(),
            stroke_opacity=0,
            fill_opacity=0,
        )
        tm_image.move_to(3.5 * RIGHT + 1.8 * DOWN)
        tm_image_placeholder.move_to(tm_box)

        if not hasattr(self, "slide_images"):
            self.slide_images = {}
        self.slide_images[12] = [ca_image, tm_image]
        self.ca_image = ca_image
        self.tm_image = tm_image

        ca_group = VGroup(ca_box)
        ca_group.move_to(3 * LEFT + 0.8 * UP)
        ca_title = Text("Cellular Automaton Adaptive Evolution", weight=BOLD, font_size=20).set_color(BLUE)
        ca_title.next_to(ca_box, UP, buff=0.2)

        ca_source_rect = RoundedRectangle(
            width=5,
            height=1.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
        )

        tm_source_rect = RoundedRectangle(
            width=5,
            height=1.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
        )

        ca_text_group = VGroup(
                Text("Source", font_size=18).set_color(BLUE),
            Text("Why Does Biological Evolution Work? A Minimal Model for\nBiological Evolution and Other Adaptive Processes", font_size=16).set_color(WHITE),
            Text("https://writings.stephenwolfram.com/2024/05/why-does-biological-evolution-work-\na-minimal-model-for-biological-evolution-and-other-adaptive-processes/", font_size=12).set_color(BLUE_B),
            Text("~Stephen Wolfram", font_size=14).set_color(ORANGE),
        ).arrange(DOWN, buff=0.15)
        ca_text_group.move_to(ca_source_rect)

        ca_source_group = VGroup(ca_source_rect, ca_text_group)
        ca_source_group.move_to(4 * LEFT + 2 * DOWN)

        tm_group = VGroup(tm_box)
        tm_group.move_to(3 * RIGHT + 1.8 * DOWN)
        tm_title = Text("Turing Machine Adaptive Evolution", weight=BOLD, font_size=20).set_color(BLUE)
        tm_title.next_to(tm_box, UP, buff=0.2)

        tm_text_group = VGroup(
                Text("Source", font_size=18).set_color(BLUE),
            Text("[WSS24] Adaptive evolution for Turing Machines", font_size=16).set_color(WHITE),
            Text("Using single point mutations; randomly selected and sequential", font_size=14).set_color(WHITE),
            Text("https://community.wolfram.com/groups/-/m/t/3209199", font_size=12).set_color(BLUE_B),
            Text("~Wolfram Summer School Project", font_size=14).set_color(ORANGE),
        ).arrange(DOWN, buff=0.15)
        tm_text_group.move_to(tm_source_rect)

        tm_source_group = VGroup(tm_source_rect, tm_text_group)
        tm_source_group.move_to(3.7 * RIGHT + 2 * UP)

        tm_arrow = CurvedArrow(
            start_point=tm_group.get_top() + RIGHT * 3.5 + DOWN * 0.3,
            end_point=tm_source_group.get_right(),
            angle=TAU/6,
            stroke_color="#324462",
            stroke_width=3,
            stroke_opacity=0.8,
        )
        ca_arrow = CurvedArrow(
            start_point=ca_group.get_left() + LEFT * 0.85,
            end_point=ca_source_group.get_top() + LEFT * 2,
            angle=TAU/6,
            stroke_color="#324462",
            stroke_width=3,
            stroke_opacity=0.8,
        )

        slide8b = VGroup(slide8b_title, ca_group, tm_group, ca_title, tm_title, ca_source_group, tm_source_group, tm_arrow, ca_arrow)
        
        slide8c_title = Text("Adaptive Evolution for Turing Machines", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide8c_title.move_to(3.2 * UP)

        tms_list = VGroup(
            Text("• 2-state, 2-color Turing machine: (2 2)TM", font_size=20).set_color(BLUE_D),
            Text("• 3-state, 2-color Turing machine: (3 2) TM", font_size=20).set_color(BLUE_D),
            Text("• 4-state, 3-color Turing machine: (4 3) TM", font_size=20).set_color(BLUE_D),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        tms_list.move_to(4.5 * LEFT + 2 * UP)

        tm_rule22 = VGroup(
            Text("(2 2) TM rule", font_size=18, weight=BOLD).set_color(BLUE),
            Tex(
                r"\{\{1,0\} \to \{2,1,-1\}, \{1,1\} \to \{2,0,1\}, \{2,1\} \to \{1,0,-1\}, \{2,0\} \to \{1,1,1\}\}",
                font_size=22,
                t2c={"2": ORANGE, "1": BLUE})
        ).arrange(DOWN, buff=0.15)
        tm_rule22.move_to(0.5 * RIGHT + 1 * UP)
        genotype_text = VGroup(Text("Also know as the genotype of the system", font_size=18, weight=BOLD).set_color(BLUE))
        genotype_text.move_to(4 * RIGHT + 2.5 * UP)

        tm_rule_box = RoundedRectangle(
            width=7.5,
            height=0.4,
            corner_radius=0.05,
            stroke_width=1,
            stroke_color=ORANGE,
            stroke_opacity=0.8,
        )
        tm_rule_box.move_to(0.5 * RIGHT + 0.85 * UP)
        tm_rule_small_box = RoundedRectangle(
            width=1.75,
            height=0.55,
            corner_radius=0.05,
            stroke_width=2,
            stroke_color=BLUE,
            stroke_opacity=0.8,
        )
        tm_rule_small_box.move_to(2.15 * LEFT + 0.85 * UP)

        tm_genotype_arrow = CurvedArrow(
            start_point=tm_rule_box.get_right(),
            end_point=genotype_text.get_bottom(),
            angle=TAU/6,
            stroke_color=ORANGE,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        small_rule_text = Tex(r"\{1, 0\} \to \{2, 1, -1\}", font_size=27, t2c={"2": ORANGE, "1": BLUE}) 
        small_rule_text.move_to(4 * LEFT + 1 * DOWN)

        small_rule_desc = Tex(
            r"\{state, color\} \to \{newstate, newcolor, direction\}",
            font_size=27,
            t2c={
                "state": ORANGE,
                "color": BLUE,
                "newstate": ORANGE,
                "newcolor": BLUE,
            }
        ) 
        small_rule_desc.move_to(4 * LEFT + 1.8 * DOWN)
        small_rule_arrow = Arrow(
            start=small_rule_text.get_bottom(),
            end=small_rule_desc.get_top(),
            stroke_width=2,
            fill_color="#324462",
            fill_opacity=0.8,
        )
        tm_srule_arrow = CurvedArrow(
            start_point=tm_rule_small_box.get_bottom(),
            end_point=small_rule_text.get_top(),
            angle=TAU/6,
            stroke_color=BLUE,
            stroke_width=3,
            stroke_opacity=0.8,
        )
        small_rule_group = VGroup(small_rule_text, small_rule_desc, small_rule_arrow, tm_srule_arrow)
        genotype_group = VGroup(tm_genotype_arrow, genotype_text)

        mutation_group = VGroup()
        tm_rules = [
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{1,1,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,1,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,-1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{2,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{1,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,0,0\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,0,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{1,1,1\\}",
            "\\{1,0\\} \\to \\{2,1,-1\\}, \\{1,1\\} \\to \\{2,0,1\\}, \\{2,1\\} \\to \\{1,0,-1\\}, \\{2,0\\} \\to \\{2,1,1\\}",
        ]

        mutation_title = Text("Single Point Mutation", font_size=18, weight=BOLD).set_color(BLUE)
        mutation_title.move_to(4 * RIGHT + 0.3 * UP)

        tm_rules_display = VGroup(Tex(r, font_size=16) for r in tm_rules).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        tm_rules_display.move_to(4 * RIGHT + 1.5 * DOWN)

        tm_rules_evolve = RoundedRectangle(
            width=1,
            height=0.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
        ) 
        tm_rules_evolve_text = Text("Evolve", font_size=18).set_color(BLUE)
        tm_rules_evolve_text.move_to(tm_rules_evolve.get_center()) 

        for i, j in enumerate([2, 7, 24, -2, -21, 22, 26, 9, -6]):
            if i == 0:
                tm_rules_display[i].set_color(ORANGE)
                continue

            color = random.choice([RED, GREEN, BLUE, ORANGE, YELLOW])
            tm_rules_display[i][j].set_color(color).scale(1.5)
            if i == 3:
                tm_rules_display[i][j-1].set_color(color)

        tm_rules_evolve_group = VGroup(tm_rules_evolve, tm_rules_evolve_text)
        tm_rules_evolve_group.move_to(1.5 * DOWN)
        mutation_group.add(mutation_title, tm_rules_display)

        tm_rules_lines_group = VGroup()
        for i in range(len(tm_rules)):
            if i == 0:
                continue

            line = Line(
                start=tm_rules_evolve_group.get_right(),
                end=tm_rules_display[i].get_left(),
                stroke_color=BLUE_D,
                stroke_width=2,
                stroke_opacity=0.8,
            )
            tm_rules_lines_group.add(line)

        slide8c = VGroup(slide8c_title, tms_list, tm_rule22, tm_rule_box, genotype_group, tm_rule_small_box, small_rule_group, mutation_group, tm_rules_evolve_group, tm_rules_lines_group)

        slide8d_title = Text("Turing Machine Lifetime Selection", font_size=38, weight=BOLD).set_color(BLUE_A)
        slide8d_title.move_to(3.2 * UP)
        mutation_group_8d = VGroup()

        mutation_title_8d = Text("Single Point Mutation", font_size=18, weight=BOLD).set_color(BLUE)
        mutation_title_8d.move_to(1.5 * LEFT + 2.3 * UP)

        tm_rules_display_8d = VGroup(Tex(r, font_size=16) for r in tm_rules).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        tm_rules_display_8d.move_to(1.5 * LEFT + 0.5 * UP)

        tm_rules_evolve_8d = RoundedRectangle(
            width=1,
            height=0.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
        )
        tm_rules_evolve_text_8d = Text("Evolve", font_size=18).set_color(BLUE)
        tm_rules_evolve_text_8d.move_to(tm_rules_evolve_8d.get_center()) 

        for i, j in enumerate([2, 7, 24, -2, -21, 22, 26, 9, -6]):
            if i == 0:
                tm_rules_display_8d[i].set_color(ORANGE)
                continue

            color = random.choice([RED, GREEN, BLUE, ORANGE, YELLOW])
            tm_rules_display_8d[i][j].set_color(color).scale(1.5)
            if i == 3:
                tm_rules_display_8d[i][j-1].set_color(color)

        tm_rules_evolve_group_8d = VGroup(tm_rules_evolve_8d, tm_rules_evolve_text_8d)
        tm_rules_evolve_group_8d.move_to(5.5 * LEFT + 0.5 * UP)
        mutation_group_8d.add(mutation_title_8d, tm_rules_display_8d)

        tm_rules_lines_group_8d = VGroup()
        life_text_group = VGroup()
        life_list = [0, 20, 12, 34, 82, 10, 22, 42, 56, 43]
        for i in range(len(tm_rules)):
            if i == 0:
                continue

            ltext = Text(f"{life_list[i]}", font_size=18).set_color(BLUE_A if i != 4 else ORANGE)
            ltext.next_to(tm_rules_display_8d[i], RIGHT, buff=0.7)
            life_text_group.add(ltext)

            line = Line(
                start=tm_rules_evolve_group_8d.get_right(),
                end=tm_rules_display_8d[i].get_left(),
                stroke_color=BLUE_D,
                stroke_width=2,
                stroke_opacity=0.8,
            )

            rline = Line(
                start=tm_rules_display_8d[i].get_right(),
                end=ltext.get_left(),
                stroke_color=BLUE_D,
                stroke_width=2,
                stroke_opacity=0.8,
            )
            tm_rules_lines_group_8d.add(line, rline)

        tm_rule22_next = VGroup(
            Text("Lived 82 Lifetime", font_size=18, weight=BOLD).set_color(BLUE),
            Tex(
                r"\{\{1,0\} \to \{2,1,-1\}, \{1,1\} \to \{2,0,1\}, \{2,1\} \to \{2,0,-1\}, \{2,0\} \to \{1,1,1\}\}",
                font_size=22,
                t2c={"2": ORANGE, "1": BLUE})
        ).arrange(DOWN, buff=0.15)
        tm_rule22_next.move_to(2 * DOWN)
        tm_rule_box_next = RoundedRectangle(
            width=7.5,
            height=0.4,
            corner_radius=0.05,
            stroke_width=1,
            stroke_color=ORANGE,
            stroke_opacity=0.8,
        )
        tm_rule_box_next.move_to(2.15 * DOWN)

        tm_rule_box_next_child = RoundedRectangle(
            width=6.3,
            height=0.4,
            corner_radius=0.05,
            stroke_width=1,
            stroke_color=BLUE_D,
            stroke_opacity=0.8,
        )
        tm_rule_box_next_child.move_to(1.14 * LEFT + 0.5 * UP)

        lifetime_arrow = CurvedArrow(
            start_point=tm_rule_box_next_child.get_right(),
            end_point=tm_rule_box_next.get_top() + 2 * RIGHT,
            stroke_color=BLUE,
            stroke_width=2,
            stroke_opacity=0.8,
            angle=-TAU/6,
        )

        tm_source_rect_next = RoundedRectangle(
            width=4,
            height=1.5,
            corner_radius=0.05,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
        )

        tm_text_group_next = VGroup(
                Text("Note On Lifetime Numbers", font_size=18).set_color(BLUE),
            Text("The results here are just for illustrations. Not actual.", font_size=16).set_color(WHITE),
            Text("Actual code and results can be found on this post", font_size=14).set_color(WHITE),
            Text("https://community.wolfram.com/groups/-/m/t/3209199", font_size=12).set_color(BLUE_B),
            Text("~Wolfram Community Post", font_size=14).set_color(ORANGE),
        ).arrange(DOWN, buff=0.15)
        tm_text_group_next.move_to(tm_source_rect_next)
        tm_note_group_next = VGroup(tm_source_rect_next, tm_text_group_next)
        tm_note_group_next.move_to(4.5 * RIGHT + 1.5 * UP)

        tm_rule22_next_group = VGroup(tm_rule22_next, tm_rule_box_next)

        mutation_life_group = VGroup(mutation_group_8d, life_text_group)
        slide8d = VGroup(slide8d_title, mutation_life_group, tm_rules_evolve_group_8d, tm_rules_lines_group_8d, tm_rule22_next_group, tm_rule_box_next_child, lifetime_arrow, tm_note_group_next)

        slide8e_title = Text("Current Work: Probabilistic Turing Machine Switch", font_size=33, weight=BOLD).set_color(BLUE_A)
        slide8e_title.move_to(3 * UP)

        tm_switch_title = Text("Molecular Memory Switch", font_size=18, weight=BOLD).set_color(BLUE)

        tm_camp = Circle(radius=0.25, fill_color=ORANGE, fill_opacity=0.8, stroke_width=0)
        tm_camp_label = Text("cAMP", font_size=14, weight=BOLD).set_color(WHITE)
        tm_camp_label.move_to(tm_camp)
        tm_camp_group = VGroup(tm_camp, tm_camp_label)
        tm_camp_group.shift(1.5 * LEFT)

        tm_camp_arrow = Arrow(
            end=camp.get_right(),
            start=camp.get_right() + RIGHT,
            fill_color="#324462",
            stroke_width=0,
            buff=0.1,
        )

        tm_creb = RoundedRectangle(
            width=0.7,
            height=0.4,
            corner_radius=0.05,
            fill_color=GREEN,
            fill_opacity=0.8,
            stroke_width=0,
        )

        tm_creb_label = Text("CREB", font_size=14, weight=BOLD).set_color(WHITE)
        tm_creb_label.move_to(tm_creb)
        tm_creb_group = VGroup(tm_creb, tm_creb_label)
        tm_creb_group.next_to(tm_camp_arrow, RIGHT, buff=0.1)

        tm_gene_bg = RoundedRectangle(
            width=0.65,
            height=0.3,
            corner_radius=0.15,
            fill_color=RED,
            fill_opacity=0.3,
            stroke_width=0,
        )
        tm_gene_switch = Circle(radius=0.1, fill_color=RED, fill_opacity=1, stroke_width=0)
        tm_gene_switch.move_to(tm_gene_bg.get_left() + 0.2 * RIGHT)
        tm_gene_label = Text("Gene ON/OFF", font_size=11).set_color(RED)
        tm_gene_label.next_to(tm_gene_bg, UP, buff=0.1)
        tm_gene_group = VGroup(tm_gene_bg, tm_gene_switch, tm_gene_label)

        self.tm_gene_switch = tm_gene_switch
        self.tm_gene_bg = tm_gene_bg

        tm_decision_text = VGroup(
            Text('"Remember or Forget"', font_size=14, slant=ITALIC).set_color(BLUE_C),
            VGroup(
                Text(
                    "CREB (c-amp response element binding) protein turns cyclic AMP gene on & off", font_size=14
                ).set_color(GREY_A),
                Text(
                    "enabling an organism to decide if it wants to remember what it has learned.", font_size=14
                ).set_color(GREY_A),
            ).arrange(DOWN, buff=0.1),
        ).arrange(DOWN, buff=0.1)
        tm_decision_text.next_to(tm_gene_group, DOWN, buff=0.3)
        tm_molecular_content = VGroup(tm_camp_group, tm_camp_arrow, tm_creb_group, tm_gene_group).arrange(RIGHT, buff=0.15)
        tm_molecular_visual = VGroup(
            tm_switch_title,
            tm_molecular_content,
            tm_decision_text,
        ).arrange(DOWN, buff=0.3)
        tm_molecular_visual.move_to(ORIGIN)

        research_question_switch = VGroup(
            Text("Is there a Turing machine that can effectively", font_size=18, weight=BOLD).set_color(WHITE),
            Text("implement a molecular switch like mechanism", font_size=18, weight=BOLD).set_color(WHITE),
            Text("to control what a system pays attention to?", font_size=18, weight=BOLD).set_color(WHITE),
        ).arrange(DOWN, buff=0.05)
        research_question_switch.move_to(4 * RIGHT + 2 * UP)

        research_q_arrow = CurvedArrow(
            end_point=tm_molecular_visual.get_right(),
            start_point=research_question_switch.get_bottom(),
            angle=-TAU/6,
            stroke_color=BLUE,
            stroke_width=2,
            stroke_opacity=0.8,
        )

        slide8e = VGroup(slide8e_title, tm_molecular_visual, research_question_switch, research_q_arrow)

        start_title = Text("Computational Memory: Outline", font_size=42, weight=BOLD).set_color(GOLD)

        outline = VGroup(
            Text("Evolution of Memory Research: Neuroscience & Psychology", font_size=24),
            Text("The Computability of Memory: Computational Systems", font_size=24).set_color(BLUE_B),
            Text("Implication for Artificial Intelligence and ARC-AGI", font_size=24),
            Text("Biological Evolution: Cellular Automata & Turing Machines", font_size=24),
            Text("The Future of Artificial Intelligence: Emergent Models", font_size=24).set_color(PURPLE_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)

        slide0 = VGroup(start_title, outline).arrange(DOWN, buff=0.5)

        slide8f_title = Text("Emergent Models: A Promising Pathway Towards AGI", font_size=35, weight=BOLD).set_color(BLUE_A)
        slide8f_title.move_to(3.2 * UP)

        em_box = RoundedRectangle(
            width=5.3,
            height=3.1,
            corner_radius=0.05,
            stroke_width=0,
            fill_opacity=0,
        )

        em_image = ImageMobject("reslides/images/em_models.png")
        em_image.set_height(3.1)
        em_image.set_width(5.3)
        em_image.set_z_index(1)
        em_image.scale(1.4)

        em_image_placeholder = Rectangle(
            width=em_image.get_width(),
            height=em_image.get_height(),
            stroke_opacity=0,
            fill_opacity=0,
        )
        em_image.move_to(2.5 * LEFT + 1.2 * UP)
        em_image_placeholder.move_to(em_box)

        if not hasattr(self, "slide_images"):
            self.slide_images = {}
        self.slide_images[16] = [em_image]
        self.em_image = em_image

        em_source_box = RoundedRectangle(
            width=4,
            height=2.5,
            corner_radius=0.1,
            stroke_width=2,
            stroke_color="#324462",
            fill_color="#1e293b",
            fill_opacity=0.8,
        )
        em_source_text = VGroup(
            Text("What they are", font_size=20).set_color(BLUE),
            Text("Dynamical systems inspired by Cellular Automata", font_size=16).set_color(WHITE),
            Text("and Turing Machines, and can be used as general", font_size=16).set_color(WHITE),
            Text("modeling means instead of Neural Networks.", font_size=16).set_color(WHITE),
            Text(" "),
            VGroup(
                Text("What they are not", font_size=20).set_color(BLUE),
                Text("Neural Networks; because EMs transition function", font_size=16).set_color(WHITE),
                Text("emerges as a way to exploit memory unlike NNs.", font_size=16).set_color(WHITE)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        em_source_text.move_to(em_source_box)
        em_source_group = VGroup(em_source_box, em_source_text)
        em_source_group.move_to(4 * RIGHT + 1 * UP)

        em_source_info = RoundedRectangle(
            width=6,
            height=1,
            fill_color="#1e293b",
            fill_opacity=0.8,
            stroke_width=2,
            stroke_color="#324462",
            corner_radius=0.1,
        )
        
        em_info = VGroup(
            Text("• https://github.com/BrightStarLabs/EM43", font_size=14).set_color(BLUE_B),
            Text("• https://github.com/BrightStarLabs/emergent-models", font_size=14).set_color(BLUE_B),
            Text("~Giacomo Bocchese & Nicola Giacobbo", font_size=14).set_color(ORANGE),
            Text("~Wolfram Institute, BrightStar Labs", font_size=14).set_color(ORANGE),
        ).arrange(DOWN, buff=0.05)
        em_info.move_to(em_source_info)
        em_info_group = VGroup(em_source_info, em_info)
        em_info_group.move_to(2.8 * DOWN)

        em_desc = VGroup(
            Text("Memory Augmentation Phenomenon", font_size=22).set_color(BLUE),
            Text("• They keep an unbounded memory within themselves like Turing Machine tape", font_size=18).set_color(GREY_A),
            Text("• Transition function is an emergent way to explore memory", font_size=18).set_color(GREY_A),
            Text("• Memory is an active process that decides how the system behaves", font_size=18).set_color(GREY_A),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        em_desc.move_to(1.2 * DOWN)

        slide8f = VGroup(slide8f_title, em_desc, em_source_group, em_info_group)

        self.slides_content = [
            slide0,
            slide1,
            slide2,
            slide3,
            slide3a,
            slide4,
            slide4a,
            slide5,
            slide6,
            slide7,
            slide8,
            slide8a,
            slide8b,
            slide8c,
            slide8d,
            slide8e,
            slide8f,
        ]

        # Store slide titles for the progress bar
        self.slide_titles = [
            "Outline",
            "A History: Neuroscience & Psychology",
            "Localization Debate",
            "Events Recording",
            "Penfield's experiments",
            "Donald Hebb's Theory",
            "Hippocampus System",
            "Neural Mechanisms",
            "Computation",
            "Modern View",
            "AI Implications",
            "Turing machines & Cellular Automaton",
            "Biological Evolution",
            "Turing Machines",
            "Turing Machine Lifetime Selection",
            "Current work",
            "Emergent Models"
        ]

    def show_slide(self, slide_num, animate=True):
        """Display a slide with optional animation"""
        if slide_num in [5, 6, 7, 8, 9, 10, 12, 13, 14]:
            animate = False

        if hasattr(self, "current_slide_images"):
            for img in self.current_slide_images:
                self.remove(img)
            self.current_slide_images = []

        if hasattr(self, "current_slide_annotations"):
            for i in self.current_slide_annotations:
                self.remove(i)
            self.current_slide_annotations = []

        if hasattr(self, "current_slide_arrows"):
            for i in self.current_slide_arrows:
                self.remove(i)
            self.current_slide_arrows = []

        for slide in self.slides_content:
            if slide in self.mobjects:
                if animate:
                    self.play(FadeOut(slide, shift=LEFT), run_time=0.2)
                else:
                    self.remove(slide)

        if 0 <= slide_num < len(self.slides_content):
            if animate:
                self.play(FadeIn(self.slides_content[slide_num], shift=RIGHT), run_time=0.5)
            else:
                self.add(self.slides_content[slide_num])

            if hasattr(self, "slide_images") and slide_num in self.slide_images:
                self.current_slide_images = self.slide_images[slide_num]
                for img in self.current_slide_images:
                    self.add(img)
            else:
                self.current_slide_images = []

            if hasattr(self, "slide_annotations") and slide_num in self.slide_annotations:
                self.current_slide_annotations = self.slide_annotations[slide_num]
                for an in self.current_slide_annotations:
                    self.add(an)
            else:
                self.current_slide_annotations = []

            if hasattr(self, "slide_arrows") and slide_num in self.slide_arrows:
                self.current_slide_arrows = self.slide_arrows[slide_num]
                for a in self.current_slide_arrows:
                    self.add(a)
            else:
                self.current_slide_annotations = []

            self.update_counter(slide_num)

            self.update_progress_bar(slide_num)

            if hasattr(self, "slide_titles"):
                self.update_slide_title(slide_num)

        self.start_slide_animations(slide_num)

    def update_counter(self, slide_num):
        """Update the slide counter"""
        new_counter = (
            VGroup(Text(f"{slide_num + 1}/{len(self.slides_content)}", font_size=16, color=WHITE))
            .arrange(RIGHT, buff=0.2)
            .to_corner(DR, buff=0.15)
        )

        self.remove(self.counter)
        self.counter = new_counter
        self.add(self.counter)

    def update_progress_bar(self, slide_num):
        """Update the progress bar"""
        progress = (slide_num + 1) / len(self.slides_content)
        new_width = self.progress_bar_bg.get_width() * progress

        self.progress_bar.become(
            Rectangle(width=new_width, height=0.01, fill_color=BLUE, fill_opacity=1, stroke_width=0).move_to(
                self.progress_bar_bg, LEFT
            )
        )

    def update_slide_title(self, slide_num):
        """Update the slide title in the header"""
        if hasattr(self, "current_slide_title"):
            self.remove(self.current_slide_title)

        self.current_slide_title = (
            Text(f"{self.slide_titles[slide_num]}", font_size=16).to_corner(UR, buff=0.15).set_color(WHITE)
        )
        self.add(self.current_slide_title)

    def on_key_press(self, symbol, modifiers):
        """Enhanced keyboard input handling"""
        char = chr(symbol).lower() if 32 <= symbol <= 126 else None

        if char == "n" or symbol == 65363:
            if self.current_slide < len(self.slides_content) - 1:
                self.current_slide += 1
                self.show_slide(self.current_slide)

        elif char == "p" or symbol == 65361:
            if self.current_slide > 0:
                self.current_slide -= 1
                self.show_slide(self.current_slide)

        elif char == "q" or symbol == 65307:
            self.quit_interaction = True

        elif char == "r":
            self.current_slide = 0
            self.show_slide(0)

        elif char == "m":
            self.current_slide = 13
            self.show_slide(13)

        elif char and char.isdigit():
            slide_num = int(char) - 1
            if 0 <= slide_num < len(self.slides_content):
                self.current_slide = slide_num
                self.show_slide(slide_num)

        elif char == "f":
            self.current_slide = 0
            self.show_slide(0)

        elif char == "l":
            self.current_slide = len(self.slides_content) - 1
            self.show_slide(self.current_slide)

        super().on_key_press(symbol, modifiers)

