import math

class FloatingObject:
    """Represents a floating/sinking object with physical properties"""
    
    def __init__(self, name, volume, density, shape="sphere", color="brown"):
        self.name = name
        self.volume = volume  # m³
        self.density = density  # kg/m³
        self.mass = volume * density  # kg
        self.shape = shape
        self.color = color
        self.position_y = 0  
        self.velocity_y = 0 
    
    def weight_force(self):
        """Calculate gravitational force (weight) on object"""
        return self.mass * 9.81
    
    def get_dimensions(self):
        """Get object dimensions based on volume and shape"""
        if self.shape == "sphere":
            radius = (3 * self.volume / (4 * math.pi)) ** (1/3)
            return {"radius": radius}
        elif self.shape == "cube":
            side = self.volume ** (1/3)
            return {"side": side}
    
    def update_position(self, net_force, dt=0.1, damping=0.9):
        """Update object position based on net force (simple physics simulation)"""
        acceleration = net_force / self.mass
        self.velocity_y += acceleration * dt
        self.velocity_y *= damping  # add damping
        self.position_y += self.velocity_y * dt

def create_material_comparison_experiment():
    """Experiment 1: Compare how different materials behave in water"""
    objects = [
        FloatingObject("Cork", 0.001, 240, "cube", "tan"),
        FloatingObject("Wood", 0.001, 600, "cube", "brown"),
        FloatingObject("Ice", 0.001, 917, "cube", "lightblue"),
        FloatingObject("Plastic", 0.001, 950, "cube", "red"),
        FloatingObject("Aluminum", 0.001, 2700, "cube", "silver"),
        FloatingObject("Steel", 0.001, 7850, "cube", "gray"),
    ]
    return objects

def create_size_comparison_experiment():
    """Experiment 2: Same material, different sizes"""
    wood_density = 600
    objects = [
        FloatingObject("Small Wood", 0.0005, wood_density, "cube", "brown"),
        FloatingObject("Medium Wood", 0.001, wood_density, "cube", "brown"),
        FloatingObject("Large Wood", 0.002, wood_density, "cube", "brown"),
        FloatingObject("Extra Large Wood", 0.004, wood_density, "cube", "brown"),
    ]
    return objects

def create_custom_object(name, volume, density, shape="cube", color="blue"):
    """Create a custom object for user experiments"""
    return FloatingObject(name, volume, density, shape, color)

def create_shape_comparison_experiment():
    """Experiment 3: Same material and volume, different shapes"""
    density = 800  # oil density - will float
    volume = 0.001
    objects = [
        FloatingObject("Sphere", volume, density, "sphere", "orange"),
        FloatingObject("Cube", volume, density, "cube", "blue"),
        FloatingObject("Cylinder", volume, density, "cylinder", "green"),
    ]
    return objects