import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../app"))
sys.path.append(BASE_DIR)
sys.path.append(os.path.join(BASE_DIR, "billing_manual"))
sys.path.append(os.path.join(BASE_DIR, "billing_invoice"))
