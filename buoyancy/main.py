import matplotlib.pyplot as plt
from physics import Buoyancy
from objetcs import FloatingObject, create_material_comparison_experiment, create_size_comparison_experiment
from visualization import BuoyancyVisualizer
from interactive import InteractiveBuoyancyDemo

class BuoyancyExperimentRunner:
    """Main class to run all experiments and demonstrations"""
    
    def __init__(self):
        self.calculator = Buoyancy()
        self.visualizer = BuoyancyVisualizer(self.calculator)
        
    def run_all_experiments(self):
        """Run all predefined experiments"""
        print("=" * 60)
        print("BUOYANCY FORCE SIMULATOR - COMPLETE ANALYSIS")
        print("=" * 60)
        print()
        
        # Experiment 1: Material Comparison
        print("EXPERIMENT 1: Different Materials in Water")
        print("-" * 40)
        objects1 = create_material_comparison_experiment()
        self.analyze_objects(objects1)
        self.visualizer.create_static_comparison(objects1, "Material Comparison")
        
        # Experiment 2: Size Comparison
        print("\nEXPERIMENT 2: Same Material, Different Sizes")
        print("-" * 40)
        objects2 = create_size_comparison_experiment()
        self.analyze_objects(objects2)
        self.visualizer.create_static_comparison(objects2, "Size Comparison - Wood")
        
        # Experiment 3: Different Fluids
        print("\nEXPERIMENT 3: Same Object in Different Fluids")
        print("-" * 40)
        test_object = FloatingObject("Test Object", 0.001, 900, "cube", "purple")
        fluids = ["water", "oil", "mercury", "alcohol"]
        
        for fluid in fluids:
            self.calculator.set_fluid(fluid)
            self.analyze_single_object(test_object, f"in {self.calculator.fluid_name}")
        
        # Reset to water
        self.calculator.set_fluid("water")
        
    def analyze_objects(self, objects):
        """Analyze and print results for multiple objects"""
        for obj in objects:
            self.analyze_single_object(obj)
        print()
        
    def analyze_single_object(self, obj, suffix=""):
        """Analyze and print results for a single object"""
        # Calculate forces
        weight = obj.weight_force()
        submerged_vol = self.calculator.get_submerged_volume(obj.volume, obj.density)
        buoyant_force = self.calculator.calculate_buoyant_force(submerged_vol)
        net_force = buoyant_force - weight
        submerged_fraction = self.calculator.get_submerged_fraction(obj.density)
        
        # Determine behavior
        if net_force > 0.0001:  # small threshold for floating point precision
            behavior = "FLOATS"
        elif abs(net_force) <= 0.0001:
            behavior = "NEUTRAL BUOYANCY"
        else:
            behavior = "SINKS"
            
        print(f"{obj.name} {suffix}:")
        print(f"  Density: {obj.density:.0f} kg/m³ | Volume: {obj.volume:.4f} m³ | Mass: {obj.mass:.4f} kg")
        print(f"  Weight: {weight:.6f} N")
        print(f"  Buoyant Force: {buoyant_force:.6f} N")
        print(f"  Net Force: {net_force:.6f} N ({'↑' if net_force > 0 else '↓' if net_force < 0 else '–'})")
        print(f"  Submerged: {submerged_fraction*100:.1f}%")
        print(f"  Behavior: {behavior}")
        print(f"  Fluid: {self.calculator.fluid_name} ({self.calculator.fluid_density:.0f} kg/m³)")
        print()
        
    def demonstrate_archimedes_principle(self):
        """Demonstrate Archimedes' principle with detailed explanation"""
        print("ARCHIMEDES' PRINCIPLE DEMONSTRATION")
        print("=" * 40)
        print("Principle: 'Any object immersed in a fluid experiences an upward")
        print("buoyant force equal to the weight of the fluid displaced by the object.'")
        print()
        print("Mathematical Formula: F_buoyant = ρ_fluid × g × V_displaced")
        print("Where:")
        print("  ρ_fluid = density of fluid (kg/m³)")
        print("  g = gravitational acceleration (9.81 m/s²)")
        print("  V_displaced = volume of fluid displaced (m³)")
        print()
        
        # Example calculation
        example_obj = FloatingObject("Example Sphere", 0.001, 800, "sphere", "orange")
        
        print(f"Example: {example_obj.name}")
        print(f"Object density: {example_obj.density} kg/m³")
        print(f"Object volume: {example_obj.volume} m³")
        print(f"Fluid density (water): {self.calculator.fluid_density} kg/m³")
        print()
        
        # For floating object, only part is submerged
        if example_obj.density < self.calculator.fluid_density:
            displaced_volume = self.calculator.get_submerged_volume(example_obj.volume, example_obj.density)
            print("Since object density < fluid density, object will float")
            print(f"Volume displaced = {displaced_volume:.6f} m³ (only submerged part)")
        else:
            displaced_volume = example_obj.volume
            print("Since object density >= fluid density, object will sink")
            print(f"Volume displaced = {displaced_volume:.6f} m³ (entire object)")
            
        buoyant_force = self.calculator.calculate_buoyant_force(displaced_volume)
        weight = example_obj.weight_force()
        
        print(f"Buoyant force = {self.calculator.fluid_density} × 9.81 × {displaced_volume:.6f}")
        print(f"              = {buoyant_force:.6f} N")
        print(f"Object weight = {weight:.6f} N")
        print(f"Net force = {buoyant_force - weight:.6f} N")
        
        if buoyant_force > weight:
            print("Result: Object floats (buoyant force > weight)")
        elif buoyant_force < weight:
            print("Result: Object sinks (buoyant force < weight)")
        else:
            print("Result: Neutral buoyancy (buoyant force = weight)")
        print()

    def run_interactive_demo(self):
        """Launch interactive demonstration"""
        print("LAUNCHING INTERACTIVE DEMONSTRATION...")
        print("Use the sliders to experiment with different parameters!")
        print("- Adjust object density and volume")
        print("- Change fluid type and density")
        print("- See real-time effects on buoyancy")
        print()
        
        demo = InteractiveBuoyancyDemo()
        plt.show()

    def demonstrate_temperature_effects(self):
        """Show how temperature affects buoyancy through fluid density changes"""
        print("TEMPERATURE EFFECTS ON BUOYANCY")
        print("=" * 35)
        print("Temperature affects fluid density, which affects buoyant force.")
        print("For water, maximum density occurs at 4°C.")
        print()
        
        test_object = FloatingObject("Ice Cube", 0.001, 917, "cube", "lightblue")
        temperatures = [0, 4, 20, 50, 90]
        
        print(f"Testing {test_object.name} (density: {test_object.density} kg/m³) at different temperatures:")
        print()
        
        original_density = self.calculator.fluid_density
        
        for temp in temperatures:
            self.calculator.set_fluid("water")  # Reset to base water density
            self.calculator.apply_temperature_effect(temp)
            
            submerged_vol = self.calculator.get_submerged_volume(test_object.volume, test_object.density)
            buoyant_force = self.calculator.calculate_buoyant_force(submerged_vol)
            weight = test_object.weight_force()
            net_force = buoyant_force - weight
            submerged_fraction = self.calculator.get_submerged_fraction(test_object.density)
            
            status = "FLOATS" if net_force > 0 else "SINKS" if net_force < -0.0001 else "NEUTRAL"
            
            print(f"  {temp:2d}°C: Water density = {self.calculator.fluid_density:.1f} kg/m³")
            print(f"        Buoyant force = {buoyant_force:.6f} N")
            print(f"        Net force = {net_force:.6f} N → {status}")
            print(f"        Submerged = {submerged_fraction*100:.1f}%")
            print()
        
        # Restore original density
        self.calculator.fluid_density = original_density