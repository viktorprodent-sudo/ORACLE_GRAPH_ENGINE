from core.pipeline import Pipeline
from config import GRAPH_SEED

def main():

    print("=" * 40)
    print("ORACLE GRAPH ENGINE")
    print(f"Seed : {GRAPH_SEED}")
    print("=" * 40)
    print()

    pipeline = Pipeline()

    pipeline.execute()


if __name__ == "__main__":

    main()