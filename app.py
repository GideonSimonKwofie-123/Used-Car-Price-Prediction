from pathlib import Path
import runpy


runpy.run_path(
    str(Path(__file__).with_name("Used_Car_Price_Estimator.py")),
    run_name="__main__",
)
