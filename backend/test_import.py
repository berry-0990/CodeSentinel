#!/usr/bin/env python
"""Quick smoke test for backend imports and core services."""
import sys
from pathlib import Path

# Test 1: FastAPI app loads
try:
    from app.main import app
    print("✓ FastAPI app loaded successfully")
except Exception as e:
    print(f"✗ FastAPI app failed: {e}")
    sys.exit(1)

# Test 2: AI service initializes with fallback
try:
    from app.services.ai_service import ai_service
    result = ai_service.generate_fix("SQL Injection", "high", "SELECT * FROM users")
    assert "fix" in result
    assert result["confidence"] > 0.7
    print("✓ AI service working with fallback")
except Exception as e:
    print(f"✗ AI service failed: {e}")
    sys.exit(1)

# Test 3: OWASP rules load
try:
    from app.services.owasp_rules import owasp_scanner
    findings = owasp_scanner.scan("eval(user_input)")
    assert isinstance(findings, list)
    print("✓ OWASP scanner working")
except Exception as e:
    print(f"✗ OWASP scanner failed: {e}")
    sys.exit(1)

# Test 4: AST service handles fallback
try:
    from app.services.ast_service import ast_service
    result = ast_service.analyze_code("test.py", "import os\nos.system('ls')")
    assert "function_count" in result
    print("✓ AST service with regex fallback working")
except Exception as e:
    print(f"✗ AST service failed: {e}")
    sys.exit(1)

print("\n✓ All core backend services validated successfully!")
