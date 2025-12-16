import pandas as pd

def load_data():
    real = pd.read_csv("data/raw/experimental_data.csv")
    return real

def fuse_data(real, synthetic):
    fused = pd.concat([real, synthetic], ignore_index=True)
    return fused

if __name__ == "__main__":
    real = load_data()
    real.to_csv("data/processed/fused_dataset.csv", index=False)
