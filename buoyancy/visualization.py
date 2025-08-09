
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
class BuoyancyVisualizer:
    """Handles all visualization aspects of the buoyancy simulation"""
    
    def __init__(self, calculator):
        self.calculator = calculator
        self.fig = None
        self.axes = None
        
    def create_static_comparison(self, objects, title="Buoyancy Comparison"):
        """Create static visualization comparing multiple objects"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        
        # Plot 1: Objects in fluid
        self._plot_objects_in_fluid(ax1, objects, title)
        
        # Plot 2: Force comparison bar chart
        self._plot_force_comparison(ax2, objects)
        
        # Plot 3: Submerged fraction
        self._plot_submerged_fractions(ax3, objects)
        
        # Plot 4: Density comparison
        self._plot_density_comparison(ax4, objects)
        
        plt.tight_layout()
        plt.show()
        
    def _plot_objects_in_fluid(self, ax, objects, title):
        """Plot objects floating/sinking in fluid"""
        water_level = 0
        container_width = len(objects) * 1.5 + 1
        
        # Draw container
        container = patches.Rectangle((-0.5, -2), container_width, 3, 
                                    linewidth=3, edgecolor='black', facecolor='none')
        ax.add_patch(container)
        
        # Draw fluid
        fluid_color = {'Water': 'lightblue', 'Oil': 'yellow', 'Mercury': 'silver', 
                      'Alcohol': 'lightgreen', 'Glycerin': 'lightyellow'}.get(self.calculator.fluid_name, 'lightblue')
        
        fluid = patches.Rectangle((-0.5, -2), container_width, 2, 
                                facecolor=fluid_color, alpha=0.3)
        ax.add_patch(fluid)
        
        # Draw fluid surface
        ax.axhline(y=water_level, color='blue', linewidth=2, alpha=0.7)
        
        # Draw objects
        for i, obj in enumerate(objects):
            x_pos = i * 1.5 + 0.5
            submerged_fraction = self.calculator.get_submerged_fraction(obj.density)
            
            # Object dimensions
            obj_height = 0.8
            obj_width = 0.6
            
            # Calculate position based on buoyancy
            if submerged_fraction >= 1.0:
                # Sinking object - sits on bottom
                y_bottom = -1.8
            else:
                # Floating object - partially submerged
                y_bottom = water_level - (obj_height * submerged_fraction)
            
            # Draw object
            obj_rect = patches.Rectangle((x_pos - obj_width/2, y_bottom), 
                                       obj_width, obj_height,
                                       facecolor=obj.color, edgecolor='black', 
                                       linewidth=1, alpha=0.8)
            ax.add_patch(obj_rect)
            
            # Add label
            ax.text(x_pos, y_bottom + obj_height + 0.1, obj.name, 
                   ha='center', va='bottom', fontsize=8, rotation=45)
            
            # Add density label
            ax.text(x_pos, y_bottom - 0.2, f'{obj.density:.0f}', 
                   ha='center', va='top', fontsize=7, weight='bold')
        
        ax.set_xlim(-1, container_width)
        ax.set_ylim(-2.5, 1.5)
        ax.set_title(f'{title}\nFluid: {self.calculator.fluid_name} (ρ = {self.calculator.fluid_density:.0f} kg/m³)')
        ax.set_ylabel('Height (m)')
        ax.grid(True, alpha=0.3)
        
    def _plot_force_comparison(self, ax, objects):
        """Plot weight vs buoyant force comparison"""
        names = [obj.name for obj in objects]
        weights = [obj.weight_force() for obj in objects]
        buoyant_forces = []
        
        for obj in objects:
            submerged_vol = self.calculator.get_submerged_volume(obj.volume, obj.density)
            buoyant_forces.append(self.calculator.calculate_buoyant_force(submerged_vol))
        
        x = np.arange(len(names))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, weights, width, label='Weight (N)', color='red', alpha=0.7)
        bars2 = ax.bar(x + width/2, buoyant_forces, width, label='Buoyant Force (N)', color='blue', alpha=0.7)
        
        ax.set_xlabel('Objects')
        ax.set_ylabel('Force (N)')
        ax.set_title('Force Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(names, rotation=45, ha='right')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar in bars1:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                   f'{height:.4f}', ha='center', va='bottom', fontsize=8)
        
        for bar in bars2:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                   f'{height:.4f}', ha='center', va='bottom', fontsize=8)
    
    def _plot_submerged_fractions(self, ax, objects):
        """Plot how much of each object is submerged"""
        names = [obj.name for obj in objects]
        fractions = [self.calculator.get_submerged_fraction(obj.density) * 100 for obj in objects]
        
        colors = [obj.color for obj in objects]
        bars = ax.bar(names, fractions, color=colors, alpha=0.7, edgecolor='black')
        
        ax.set_xlabel('Objects')
        ax.set_ylabel('Submerged Fraction (%)')
        ax.set_title('Percentage Submerged')
        ax.set_ylim(0, 110)
        plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        ax.grid(True, alpha=0.3)
        
        # Add percentage labels on bars
        for bar, fraction in zip(bars, fractions):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                   f'{fraction:.1f}%', ha='center', va='bottom', fontsize=9)
    
    def _plot_density_comparison(self, ax, objects):
        """Plot density comparison with fluid density reference"""
        names = [obj.name for obj in objects]
        densities = [obj.density for obj in objects]
        
        colors = ['red' if d >= self.calculator.fluid_density else 'green' for d in densities]
        bars = ax.bar(names, densities, color=colors, alpha=0.7, edgecolor='black')
        
        # Add fluid density reference line
        ax.axhline(y=self.calculator.fluid_density, color='blue', linestyle='--', 
                  linewidth=2, label=f'{self.calculator.fluid_name} density')
        
        ax.set_xlabel('Objects')
        ax.set_ylabel('Density (kg/m³)')
        ax.set_title('Density Comparison')
        plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add density values on bars
        for bar, density in zip(bars, densities):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + max(densities)*0.01,
                   f'{density:.0f}', ha='center', va='bottom', fontsize=8)