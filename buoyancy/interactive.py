import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.widgets import Slider, Button
from physics import Buoyancy
from objetcs import FloatingObject

class InteractiveBuoyancyDemo:
    """Interactive demonstration with sliders and real-time updates"""
    
    def __init__(self):
        self.calculator = Buoyancy()
        self.current_object = FloatingObject("Custom Object", 0.001, 1000, "cube", "blue")
        self.setup_interactive_plot()
        
    def setup_interactive_plot(self):
        """Setup interactive plot with sliders"""
        self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(15, 8))
        plt.subplots_adjust(bottom=0.35)
        
        # Create sliders
        slider_color = 'lightgoldenrodyellow'
        
        ax_density = plt.axes([0.15, 0.25, 0.3, 0.03], facecolor=slider_color)
        ax_volume = plt.axes([0.15, 0.20, 0.3, 0.03], facecolor=slider_color)
        ax_fluid_density = plt.axes([0.15, 0.15, 0.3, 0.03], facecolor=slider_color)
        ax_temperature = plt.axes([0.15, 0.10, 0.3, 0.03], facecolor=slider_color)
        
        self.slider_density = Slider(ax_density, 'Object Density\n(kg/m³)', 100, 3000, valinit=1000, valfmt='%.0f')
        self.slider_volume = Slider(ax_volume, 'Object Volume\n(m³)', 0.0001, 0.005, valinit=0.001, valfmt='%.4f')
        self.slider_fluid_density = Slider(ax_fluid_density, 'Fluid Density\n(kg/m³)', 500, 2000, valinit=1000, valfmt='%.0f')
        self.slider_temperature = Slider(ax_temperature, 'Temperature\n(°C)', -10, 50, valinit=20, valfmt='%.0f')
        
        # Fluid selection buttons
        ax_button = plt.axes([0.15, 0.05, 0.1, 0.03])
        self.button_water = Button(ax_button, 'Water')
        ax_button2 = plt.axes([0.26, 0.05, 0.1, 0.03])
        self.button_oil = Button(ax_button2, 'Oil')
        ax_button3 = plt.axes([0.37, 0.05, 0.1, 0.03])
        self.button_mercury = Button(ax_button3, 'Mercury')
        
        # Connect events
        self.slider_density.on_changed(self.update_plot)
        self.slider_volume.on_changed(self.update_plot)
        self.slider_fluid_density.on_changed(self.update_plot)
        self.slider_temperature.on_changed(self.update_plot)
        self.button_water.on_clicked(lambda x: self.set_fluid('water'))
        self.button_oil.on_clicked(lambda x: self.set_fluid('oil'))
        self.button_mercury.on_clicked(lambda x: self.set_fluid('mercury'))
        
        # Initial plot
        self.update_plot(None)
        
    def set_fluid(self, fluid_type):
        """Set fluid type and update slider"""
        self.calculator.set_fluid(fluid_type)
        self.slider_fluid_density.set_val(self.calculator.fluid_density)
        self.update_plot(None)
        
    def update_plot(self, val):
        """Update plot based on slider values"""
        # Update object properties
        self.current_object.density = self.slider_density.val
        self.current_object.volume = self.slider_volume.val
        self.current_object.mass = self.current_object.density * self.current_object.volume
        
        # Update fluid properties
        self.calculator.fluid_density = self.slider_fluid_density.val
        self.calculator.apply_temperature_effect(self.slider_temperature.val)
        
        # Clear axes
        self.ax1.clear()
        self.ax2.clear()
        
        # Plot 1: Object visualization
        self.plot_single_object()
        
        # Plot 2: Force analysis
        self.plot_force_analysis()
        
        self.fig.canvas.draw()
        
    def plot_single_object(self):
        """Plot single object in fluid"""
        water_level = 0
        submerged_fraction = self.calculator.get_submerged_fraction(self.current_object.density)
        
        # Container
        container = patches.Rectangle((-1, -2), 2, 3, linewidth=3, edgecolor='black', facecolor='none')
        self.ax1.add_patch(container)
        
        # Fluid
        fluid = patches.Rectangle((-1, -2), 2, 2, facecolor='lightblue', alpha=0.3)
        self.ax1.add_patch(fluid)
        self.ax1.axhline(y=water_level, color='blue', linewidth=2)
        
        # Object
        obj_height = 0.8
        obj_width = 0.6
        
        if submerged_fraction >= 1.0:
            y_bottom = -1.8  # sits on bottom
            status = "SINKING"
            status_color = "red"
        else:
            y_bottom = water_level - (obj_height * submerged_fraction)
            status = "FLOATING"
            status_color = "green"
        
        obj_rect = patches.Rectangle((-obj_width/2, y_bottom), obj_width, obj_height,
                                   facecolor=self.current_object.color, edgecolor='black', 
                                   linewidth=2, alpha=0.8)
        self.ax1.add_patch(obj_rect)
        
        # Add measurements and labels
        self.ax1.text(0, 1.2, f'Status: {status}', ha='center', fontsize=12, 
                     weight='bold', color=status_color)
        self.ax1.text(0, 1.0, f'Submerged: {submerged_fraction*100:.1f}%', ha='center', fontsize=10)
        
        self.ax1.set_xlim(-1.5, 1.5)
        self.ax1.set_ylim(-2.5, 1.5)
        self.ax1.set_title(f'Object in {self.calculator.fluid_name}')
        self.ax1.set_ylabel('Height (m)')
        self.ax1.grid(True, alpha=0.3)
        
    def plot_force_analysis(self):
        """Plot force analysis"""
        # Calculate forces
        weight = self.current_object.weight_force()
        submerged_vol = self.calculator.get_submerged_volume(self.current_object.volume, self.current_object.density)
        buoyant_force = self.calculator.calculate_buoyant_force(submerged_vol)
        net_force = buoyant_force - weight
        
        # Force diagram
        forces = ['Weight', 'Buoyant Force', 'Net Force']
        values = [weight, buoyant_force, net_force]
        colors = ['red', 'blue', 'green' if net_force >= 0 else 'orange']
        
        bars = self.ax2.bar(forces, values, color=colors, alpha=0.7, edgecolor='black')
        
        # Add zero line
        self.ax2.axhline(y=0, color='black', linestyle='-', linewidth=1)
        
        # Labels
        for bar, value in zip(bars, values):
            height = bar.get_height()
            self.ax2.text(bar.get_x() + bar.get_width()/2., 
                         height + (0.01 if height >= 0 else -0.01),
                         f'{value:.6f} N', ha='center', 
                         va='bottom' if height >= 0 else 'top', fontsize=9)
        
        self.ax2.set_ylabel('Force (N)')
        self.ax2.set_title('Force Analysis')
        self.ax2.grid(True, alpha=0.3)
        
        # Add physics information
        info_text = f"""
Object Properties:
• Density: {self.current_object.density:.0f} kg/m³
• Volume: {self.current_object.volume:.4f} m³
• Mass: {self.current_object.mass:.4f} kg

Fluid Properties:
• {self.calculator.fluid_name} density: {self.calculator.fluid_density:.0f} kg/m³
• Temperature: {self.slider_temperature.val:.0f}°C

Physics:
• Weight = mg = {weight:.6f} N
• Buoyant Force = ρ_fluid × g × V_sub = {buoyant_force:.6f} N
• Submerged Volume: {submerged_vol:.6f} m³
"""
        
        self.ax2.text(1.1, 0.5, info_text, transform=self.ax2.transAxes, fontsize=8,
                     verticalalignment='center', bbox=dict(boxstyle="round,pad=0.3", 
                     facecolor="lightgray", alpha=0.8))