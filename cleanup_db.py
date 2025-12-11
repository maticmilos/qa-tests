#!/usr/bin/env python3
"""Clean up test database - delete all entities"""

import os
from dotenv import load_dotenv
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from api_clients.auth_client import AuthClient
from api_clients.features_client import FeaturesClient
from api_clients.testcases_client import TestCasesClient
from api_clients.testplans_client import TestPlansClient
from api_clients.testruns_client import TestRunsClient

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")
USERNAME = os.getenv("TEST_USERNAME", "testuser")
PASSWORD = os.getenv("TEST_PASSWORD", "testpass123")

def cleanup():
    print(f"🧹 Cleaning up database at {API_BASE_URL}...")

    # Authenticate
    auth_client = AuthClient(API_BASE_URL)
    token = auth_client.authenticate(USERNAME, PASSWORD)
    print(f"✅ Authenticated as {USERNAME}")

    # Initialize clients
    testruns_client = TestRunsClient(API_BASE_URL)
    testruns_client.set_jwt_token(token)

    testplans_client = TestPlansClient(API_BASE_URL)
    testplans_client.set_jwt_token(token)

    testcases_client = TestCasesClient(API_BASE_URL)
    testcases_client.set_jwt_token(token)

    features_client = FeaturesClient(API_BASE_URL)
    features_client.set_jwt_token(token)

    # Delete in correct order (to avoid foreign key issues)
    # 1. TestRuns (references TestPlans)
    print("\n📋 Deleting TestRuns...")
    testruns = testruns_client.list_testruns()
    if len(testruns)>2:
        for tr in testruns[:-2]:
            testruns_client.delete_testrun(tr['id'])
            print(f"  ❌ Deleted TestRun: {tr.get('name', tr['id'])}")
        print(f"✅ Deleted {len(testruns)} test runs")

    # 2. TestPlans (references TestCases)
    print("\n📋 Deleting TestPlans...")
    testplans = testplans_client.list_testplans()
    if len(testplans)>2:
        for tp in testplans[:-2]:
            testplans_client.delete_testplan(tp['id'])
            print(f"  ❌ Deleted TestPlan: {tp['name']}")
        print(f"✅ Deleted {len(testplans)} test plans")

    # 3. TestCases (references Features)
    print("\n📋 Deleting TestCases...")
    testcases = testcases_client.list_testcases()
    if len(testcases)>2:
        for tc in testcases[:-2]:
            testcases_client.delete_testcase(tc['id'])
            print(f"  ❌ Deleted TestCase: {tc['name']}")
        print(f"✅ Deleted {len(testcases)} test cases")

    # 4. Features
    print("\n📋 Deleting Features...")
    features = features_client.list_features()
    if len(features)>2:
        for f in features[:-2]:
            features_client.delete_feature(f['id'])
            print(f"  ❌ Deleted Feature: {f['name']}")
        print(f"✅ Deleted {len(features)} features")

    print("\n✨ Database cleaned successfully!")

if __name__ == "__main__":
    try:
        cleanup()
    except Exception as e:
        print(f"\n❌ Error during cleanup: {e}")
        sys.exit(1)