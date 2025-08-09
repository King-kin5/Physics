import math

class Buoyancy:
    def __init__(self, fluid_density=1000, gravity=9.81):
        self.fluid_density = fluid_density  # kg/m³
        self.gravity = gravity  # m/s²
        self.fluid_name = "Water"
    
    def set_fluid(self, fluid_type):
        fluids = {
            "water": (1000, "Water"),
            "oil": (800, "Oil"),
            "mercury": (13534, "Mercury"),
            "alcohol": (789, "Alcohol"),
            "glycerin": (1260, "Glycerin")
        }  
        if fluid_type.lower() in fluids:
            self.fluid_density, self.fluid_name = fluids[fluid_type.lower()]
    
    def calculate_buoyant_force(self, submerged_volume):
        """Calculate buoyant force using Archimedes' principle: Fb = ρ_fluid × g × V_submerged"""
        return self.fluid_density * self.gravity * submerged_volume
    
    def get_submerged_volume(self, object_volume, object_density):
        """Calculate what fraction of object is submerged based on density equilibrium"""
        if object_density >= self.fluid_density:
            return object_volume  # fully submerged (sinks)
        else:
            return object_volume * (object_density / self.fluid_density)
    
    def get_submerged_fraction(self, object_density):
        """Get the fraction of object that's submerged (0 to 1)"""
        if object_density >= self.fluid_density:
            return 1.0  # fully submerged
        else:
            return object_density / self.fluid_density
    
    def calculate_net_force(self, obj):
        """Calculate net force on object (positive = upward)"""
        submerged_vol = self.get_submerged_volume(obj.volume, obj.density)
        buoyant_force = self.calculate_buoyant_force(submerged_vol)
        weight = obj.weight_force()
        return buoyant_force - weight
    
    def apply_temperature_effect(self, temperature_celsius):
        """Apply temperature effect on water density (simplified model)"""
        if self.fluid_name == "Water":
            base_density = 1000
            temp_factor = 1 - abs(temperature_celsius - 4) * 0.0001
            self.fluid_density = base_density * temp_factor