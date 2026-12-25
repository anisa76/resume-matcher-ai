
import pytest
from normalizer import extract_skills

def test_python():
    assert "Python" in extract_skills("I use Python")

def test_javascript():
    assert "JavaScript" in extract_skills("JavaScript developer")

def test_cpp():
    assert "C++" in extract_skills("C++ programming")

def test_csharp():
    assert "C#" in extract_skills("C# developer")

def test_nodejs():
    assert "Node.js" in extract_skills("Node.js developer")

def test_dotnet():
    assert ".NET" in extract_skills(".NET developer")

def test_empty():
    assert extract_skills("") == []

def test_none():
    assert extract_skills(None) == []

def test_duplicates():
    result = extract_skills("Python Python python")
    assert result.count("Python") == 1

def test_case_insensitive():
    assert "Python" in extract_skills("PYTHON")

def test_go():
    assert "Go" in extract_skills("I use Go language")

def test_google_false_positive():
    assert "Go" not in extract_skills("I use Google")

def test_pythonista_false_positive():
    assert "Python" not in extract_skills("Pythonista")

def test_react():
    assert "React" in extract_skills("React developer")

def test_docker():
    assert "Docker" in extract_skills("Docker and Kubernetes")
