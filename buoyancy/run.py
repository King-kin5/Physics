from main import BuoyancyExperimentRunner

def main():
    """Main function to run the complete buoyancy simulator"""
    
    print("WELCOME TO THE BUOYANCY FORCE SIMULATOR!")
    print("=" * 60)
    print("This comprehensive simulator demonstrates Archimedes' principle")
    print("and buoyancy effects through interactive visualizations.")
    print("=" * 60)
    print()
    
    # Create main runner
    runner = BuoyancyExperimentRunner()
    
    # Menu system
    while True:
        print("\n📋 MAIN MENU:")
        print("1. Run All Standard Experiments")
        print("2. Interactive Real-time Demo")
        print("3. Archimedes' Principle Explanation")
        print("4. Temperature Effects Demo")
 
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '0':
                print("\n👋 Thank you for using the Buoyancy Simulator!")
                print("Remember: F_buoyant = ρ_fluid × g × V_displaced")
                break
                
            elif choice == '1':
                runner.run_all_experiments()
                
            elif choice == '2':
                runner.run_interactive_demo()
                
            elif choice == '3':
                runner.demonstrate_archimedes_principle()
                
            elif choice == '4':
                runner.demonstrate_temperature_effects()
                
            else:
                print("❌ Invalid choice! Please enter a number from 0-9.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            print("Please try again.")


# Run the program
if __name__ == "__main__":
    main()