"""Tests that the build configuration files exist and are valid."""

import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = '.github/workflows/ci.yml'
DEPLOY_COPY = 'deploy/ci.yml'


def read(rel):
    path = ROOT / rel
    assert path.is_file(), rel + ' is missing'
    return path.read_text(encoding='utf-8')


def test_pyproject_has_project_metadata():
    text = read('pyproject.toml')
    assert 'name = "agent_workflow_demo"' in text
    assert 'requires-python = ">=3.9"' in text
    assert 'setuptools' in text
    assert 'build-backend = "setuptools.build_meta"' in text


def test_pyproject_has_no_runtime_dependencies():
    text = read('pyproject.toml')
    assert 'dependencies = []' in text


def test_pyproject_restricts_package_discovery():
    text = read('pyproject.toml')
    assert 'agent_workflow_demo*' in text


def test_requirements_contains_pytest():
    lines = [ln.strip() for ln in read('requirements.txt').splitlines()]
    assert 'pytest' in lines


def test_package_init_files_exist():
    assert (ROOT / 'agent_workflow_demo' / '__init__.py').is_file()
    mm_init = ROOT / 'agent_workflow_demo' / 'mobile_messaging' / '__init__.py'
    assert mm_init.is_file()


def test_mobile_messaging_importable_from_project_root(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT))
    module = importlib.import_module('agent_workflow_demo.mobile_messaging')
    assert hasattr(module, 'MessageInput')
    assert hasattr(module, 'StatusIndicator')


def test_dockerfile_references_existing_requirements():
    text = read('Dockerfile')
    assert 'requirements.txt' in text
    assert (ROOT / 'requirements.txt').is_file()


def test_github_workflow_exists_with_expected_commands():
    text = read(WORKFLOW)
    assert 'pytest tests/' in text
    assert 'pip install -e .' in text


def test_workflow_steps_are_in_order():
    text = read(WORKFLOW)
    install = text.index('pip install -e .')
    tests = text.index('pytest tests/')
    lint = text.index('flake8 agent_workflow_demo/')
    assert install < tests < lint


def test_no_once_key_in_workflows():
    for rel in (WORKFLOW, DEPLOY_COPY):
        text = read(rel)
        assert 'once: true' not in text, rel
        for line in text.splitlines():
            assert not line.strip().startswith('once:'), rel


def test_deploy_copy_identical_to_github_workflow():
    assert read(DEPLOY_COPY) == read(WORKFLOW)


def test_workflow_has_top_level_keys():
    lines = read(WORKFLOW).splitlines()
    assert any(ln.startswith('name:') for ln in lines)
    assert any(ln.startswith('on:') for ln in lines)
    assert any(ln.startswith('jobs:') for ln in lines)


def test_deploy_md_has_starting_a_build_section():
    text = read('DEPLOY.md')
    assert 'Starting a build' in text
    assert 'pip install -e .' in text
    assert 'pytest tests/' in text
    assert 'docker build -t agent_workflow_demo .' in text


def test_starting_a_build_section_is_near_top():
    text = read('DEPLOY.md')
    heading = text.index('Starting a build')
    other = text.index('Running the CI Pipeline')
    assert heading < other
