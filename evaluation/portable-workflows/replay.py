import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from research_lab.portable_workflow_replay import main
raise SystemExit(main())
