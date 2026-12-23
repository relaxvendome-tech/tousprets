# -*- coding: utf-8 -*-
"""Remplacé par catalogue.py (déc. 2026). Conservé pour les anciennes procédures : lance le générateur unique."""
import os, runpy, sys
def main():
    sys.argv = ['catalogue.py']; runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalogue.py'), run_name='__main__')
if __name__ == '__main__': main()
