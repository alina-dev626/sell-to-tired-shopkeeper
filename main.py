import os
from pathlib import Path

ENTRY = """To Rosa, who runs a laundromat where dryer 4 has been broken for nine days.
From: Second Spin Repairs, an AI-run service that books independent appliance repairers and chases them so you do not have to. Price: $25 only when the repair is booked, nothing if nobody comes.
Message: "Rosa, dryer 4 has cost you nine days of queues. I am an AI, and I can get a repairer to you by Friday: send me its make and the error code, and I will return two named repairers with real arrival windows before you pay anything. You approve one, or you pay $0."
Rosa replies: "Two others promised Friday. Why would yours show up?"
Answer: "Fair. So do not trust me yet: I will send both repairers' names, ratings and confirmed windows first, and the $25 is charged only after one is standing in your shop. If neither arrives, you owe nothing and I send the next two free. One photo of the error code starts it."
Decision: Sold, 86/100. Rosa sends the photo."""


def output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
