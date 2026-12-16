from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent

def analyze(root):
    df = pd.read_csv(root / "data/wafer_demo.csv")
    assert df.wafer_id.is_unique
    assert not df.isna().any().any()
    assert df.fail.isin([0, 1]).all()
    assert (df.thickness_nm > 0).all()
    df["oos"] = ~df.thickness_nm.between(97, 103)
    assert (df.oos.astype(int) == df.fail).all()
    summary = df.groupby("tool").agg(
        n=("wafer_id", "size"),
        mean_nm=("thickness_nm", "mean"),
        sd_nm=("thickness_nm", "std"),
        fail_rate=("fail", "mean"))
    print(summary)
    print("Yield:", 1 - df.fail.mean())
    out = root / "results"
    out.mkdir(exist_ok=True)
    summary.to_csv(out / "summary.csv")
    ax = df.sort_values("sequence").plot(
        x="sequence", y="thickness_nm", marker="o")
    ax.axhline(97, linestyle="--")
    ax.axhline(103, linestyle="--")
    ax.set_ylabel("Thickness (nm)")
    plt.tight_layout()
    plt.savefig(out / "trend.png")
    plt.close()
    return df, summary

if __name__ == "__main__":
    analyze(ROOT)
