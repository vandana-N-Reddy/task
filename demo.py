"""
Demo module for testing and demonstration purposes
Contains sample data structures and functions
"""

class DataDemo:
    """Demonstration class for data handling"""
    
    def __init__(self):
        self.data = []
        self.version = "1.0"
    
    def add_item(self, item):
        """Add an item to the demo data"""
        self.data.append(item)
        print(f"Added item: {item}")
    
    def get_all_items(self):
        """Return all items in the demo data"""
        return self.data
    
    def clear_data(self):
        """Clear all demo data"""
        self.data = []
        print("Demo data cleared")
    
    def display_info(self):
        """Display information about the demo"""
        print(f"Demo version: {self.version}")
        print(f"Total items: {len(self.data)}")
        print(f"Items: {self.data}")


def demo_function():
    """Main demo function"""
    demo = DataDemo()
    
    # Add sample data
    sample_items = ["item1", "item2", "item3", "item4"]
    for item in sample_items:
        demo.add_item(item)
    
    # Display information
    demo.display_info()
    
    return demo


if __name__ == "__main__":
    print("Running Demo Module")
    print("-" * 50)
    result = demo_function()
    print("-" * 50)
    print("Demo completed successfully!")
