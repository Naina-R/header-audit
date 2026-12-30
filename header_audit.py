#!/usr/bin/env python3
"""Audit HTTP response security headers for a target URL."""

import argparse
import sys

import httpx
from rich.console import Console