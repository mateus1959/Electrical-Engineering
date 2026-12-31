from utils import reflected_power_percentage

def main():
    s11_db = -7.389

    print(f"Reflected power: {reflected_power_percentage(s11_db):.2f}%")

if __name__ == "__main__":
    main()