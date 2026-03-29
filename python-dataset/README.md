# Python Dataset - Complete

## Overview
A complete Python dataset with 3 tasks for data processing and utility functions.

**Location:** `e:\anvil\anvil\python-dataset\`
**Language:** Python 3.11
**Tasks:** 3

---

## Dataset Structure

```
python-dataset/
├── Dockerfile                    # Base environment (Python 3.11)
├── requirements.txt              # pytest
├── my-repo/                      # Git repository (.git)
│   ├── app.py
│   ├── config.py
│   ├── utils.py
│   └── .git/
├── task-1/                       # Email Validation
│   ├── Dockerfile
│   ├── task_tests.py
│   └── instance_info.txt
├── task-2/                       # JSON Parsing
│   ├── Dockerfile
│   ├── task_tests.py
│   └── instance_info.txt
└── task-3/                       # Numeric Range Filter
    ├── Dockerfile
    ├── task_tests.py
    └── instance_info.txt
```

---

## Tasks

### Task 1: Add Email Validation Function
**Problem:** Implement `validate_email` function
- Checks basic email format (@ and .)
- Returns True/False
- File: `utils.py`

**Tests:**
- `test_validate_email_exists` - Function exists
- `test_validate_email_valid` - Validates email format
- `test_validate_email_invalid` - Handles invalid input

**Solution Patch:** `task1_patch.diff`

---

###Task 2: Add Safe JSON Parsing Function
**Problem:** Implement `parse_json` function
- Safely parses JSON strings
- Returns parsed object or None
- Uses try-except error handling
- File: `utils.py`

**Tests:**
- `test_parse_json_exists` - Function exists
- `test_parse_json_imports` - json module imported
- `test_parse_json_error_handling` - try-except present

**Solution Patch:** `task2_patch.diff`

---

### Task 3: Add Numeric Range Filter Function
**Problem:** Implement `filter_by_range` function
- Filters items by numeric field
- Supports min/max range
- Works with list of dictionaries
- File: `utils.py`

**Tests:**
- `test_filter_by_range_exists` - Function exists
- `test_filter_by_range_parameters` - Has min/max params
- `test_filter_by_range_logic` - Filter logic present

**Solution Patch:** `task3_patch.diff`

---

## Next Steps

### 1. Validate Dataset
```bash
cd e:\anvil\anvil
uv run anvil validate-dataset -d python-dataset
```

### 2. Convert to Anvil Format
```bash
uv run anvil convert-dataset -d python-dataset -u shrutidss
```

### 3. Publish Docker Images
```bash
# Requires Docker to be running
uv run anvil publish-images --dataset python-dataset -u shrutidss --repo anvil-images
```

### 4. Build Docker Image Manually (Alternative)
```bash
cd python-dataset
docker build -t shrutidss/anvil:python-dataset-base .
docker tag shrutidss/anvil:python-dataset-base shrutidss/anvil:latest
docker push shrutidss/anvil:python-dataset-base
```

---

## Files Generated

**Problem Statements:**
- `task1_problem.md` - Email validation task
- `task2_problem.md` - JSON parsing task
- `task3_problem.md` - Range filtering task

**Tests:**
- `task1_tests.py`, `task2_tests.py`, `task3_tests.py`

**Solution Patches:**
- `task1_patch.diff`, `task2_patch.diff`, `task3_patch.diff`

---

## Ready to Use

✅ Python repository with git history
✅ 3 well-defined tasks
✅ Comprehensive test suites
✅ Solution patches
✅ Docker configuration

Ready for:
- Dataset validation
- Format conversion
- Docker image building
- Evaluation with agents

---

## Example: Run Task 1 Locally (Manual Test)

```bash
cd python-dataset/my-repo

# Check email validation function should NOT exist yet
grep "validate_email" utils.py  # Should fail

# Apply the patch
git apply ../task1_patch.diff

# Verify function exists
grep "def validate_email" utils.py  # Should succeed

# Run tests
pytest ../task-1/task_tests.py -v

# Reset for next task
git reset --hard HEAD
```

---

Generated: 2026-03-29
