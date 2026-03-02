import utils

def main():
    try:
        #citire
        v1, v2 = utils.citire_vectori('input.txt')
        print(f"Vectorul 1: {v1}")
        print(f"Vectorul 2: {v2}")

        #manhattan distance fara scipy
        rezultat = utils.manhattan_distance(v1, v2)
        print(f"Distanta Manhattan (fara scipy): {rezultat}")

        #manhattan distance cu scipy
        rezultat_scipy = utils.manhattan_distance_scipy(v1, v2)
        print(f"Distanta Manhattan (cu scipy): {rezultat_scipy}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()