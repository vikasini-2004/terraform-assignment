from googleapiclient import discovery
from googleapiclient.errors import HttpError
from google.auth import default as google_auth_default

# Build IAM + Cloud Resource Manager clients
def build_clients():
    credentials, _ = google_auth_default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    iam = discovery.build("iam", "v1", credentials=credentials, cache_discovery=False)
    crm = discovery.build("cloudresourcemanager", "v1", credentials=credentials, cache_discovery=False)
    return iam, crm

# Create service account
def create_service_account(project_id, sa_id, display_name):
    iam, _ = build_clients()
    email = f"{sa_id}@{project_id}.iam.gserviceaccount.com"

    # Check if already exists
    try:
        iam.projects().serviceAccounts().get(
            name=f"projects/{project_id}/serviceAccounts/{email}"
        ).execute()
        print(f"[INFO] Service account already exists: {email}")
        return email
    except HttpError as e:
        if e.resp.status != 404:
            raise

    body = {
        "accountId": sa_id,
        "serviceAccount": {"displayName": display_name}
    }

    iam.projects().serviceAccounts().create(
        name=f"projects/{project_id}", body=body
    ).execute()

    print(f"[OK] Created service account: {email}")
    return email

# Get project IAM policy
def get_policy(project_id):
    _, crm = build_clients()
    return crm.projects().getIamPolicy(
        resource=project_id,
        body={"options": {"requestedPolicyVersion": 3}}
    ).execute()

# Set project IAM policy
def set_policy(project_id, policy):
    _, crm = build_clients()
    return crm.projects().setIamPolicy(
        resource=project_id,
        body={"policy": policy}
    ).execute()

# Assign one IAM role
def assign_role(project_id, sa_email, role):
    member = f"serviceAccount:{sa_email}"
    policy = get_policy(project_id)

    bindings = policy.setdefault("bindings", [])

    # Check if role exists & add binding
    for b in bindings:
        if b["role"] == role:
            if member not in b["members"]:
                b["members"].append(member)
                print(f"[OK] Assigned role {role} to {sa_email}")
            else:
                print(f"[INFO] Role {role} already assigned to {sa_email}")
            set_policy(project_id, policy)
            return

    # Role not in policy → create new binding
    bindings.append({"role": role, "members": [member]})
    set_policy(project_id, policy)
    print(f"[OK] Assigned role {role} to {sa_email}")

# MAIN
def main():
    project_id = "vikasini-assign"  
    sa_id = "my-simple-sa"           # service account ID (no @)
    display_name = "My Simple Service Account"
    role = "roles/storage.objectViewer"  # one role

    email = create_service_account(project_id, sa_id, display_name)
    assign_role(project_id, email, role)

if __name__ == "__main__":
    main()