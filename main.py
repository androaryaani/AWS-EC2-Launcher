import streamlit as st
import boto3
import os

st.title("🚀 Simple AWS EC2 Manager")

# Settings
if 'region' not in st.session_state:
    st.session_state.region = "ap-southeast-1"
if 'instance_type' not in st.session_state:
    st.session_state.instance_type = "t2.micro"
if 'ami_id' not in st.session_state:
    st.session_state.ami_id = "ami-0a3ece531caa5d49d"
if 'instance_id' not in st.session_state:
    st.session_state.instance_id = None

# AWS Configuration Settings
if 'aws_access_key' not in st.session_state:
    st.session_state.aws_access_key = ""
if 'aws_secret_key' not in st.session_state:
    st.session_state.aws_secret_key = ""
if 'aws_configured' not in st.session_state:
    st.session_state.aws_configured = False

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Choose Action", ["Launch Instance", "Terminate Instance", "AWS Configuration", "Settings"])

# Function to get configured boto3 client
def get_ec2_resource():
    if st.session_state.aws_configured:
        return boto3.resource(
            "ec2",
            region_name=st.session_state.region,
            aws_access_key_id=st.session_state.aws_access_key,
            aws_secret_access_key=st.session_state.aws_secret_key
        )
    else:
        # Use default credentials (environment variables or AWS CLI)
        return boto3.resource("ec2", region_name=st.session_state.region)

if page == "Launch Instance":
    st.header("Launch New Instance")
    st.info(f"Region: {st.session_state.region} | Type: {st.session_state.instance_type}")
    
    # Check AWS Configuration Status
    if st.session_state.aws_configured:
        st.success("✅ AWS Credentials Configured")
    else:
        st.warning("⚠️ Using default AWS credentials (environment/CLI)")

    if st.button("🚀 Launch Instance"):
        if st.session_state.instance_id:
            st.warning("Already an active instance running!")
        else:
            try:
                ec2 = get_ec2_resource()
                instances = ec2.create_instances(
                    InstanceType=st.session_state.instance_type,
                    ImageId=st.session_state.ami_id,
                    MinCount=1,
                    MaxCount=1
                )
                instance = instances[0]
                instance.wait_until_running()
                instance.load()
                st.session_state.instance_id = instance.id
                st.success(f"✅ Instance {instance.id} launched!")
                st.write(f"Public IP: {instance.public_ip_address}")
            except Exception as e:
                st.error(f"Error: {e}")

elif page == "Terminate Instance":
    st.header("Terminate Instance")
    
    # Check AWS Configuration Status
    if st.session_state.aws_configured:
        st.success("✅ AWS Credentials Configured")
    else:
        st.warning("⚠️ Using default AWS credentials (environment/CLI)")
    
    if st.session_state.instance_id:
        if st.button("🗑️ Terminate Instance"):
            try:
                ec2 = get_ec2_resource()
                instance = ec2.Instance(st.session_state.instance_id)
                instance.terminate()
                st.session_state.instance_id = None
                st.success("Instance terminated!")
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.info("No active instance to terminate.")

elif page == "AWS Configuration":
    st.header("🔐 AWS Configuration")
    st.markdown("Configure your AWS credentials to use this application.")
    
    # Current Status
    if st.session_state.aws_configured:
        st.success("✅ AWS Credentials are configured and active")
    else:
        st.info("ℹ️ Currently using default AWS credentials (environment/CLI)")
    
    # Configuration Form
    st.subheader("Enter AWS Credentials")
    
    col1, col2 = st.columns(2)
    
    with col1:
        new_access_key = st.text_input(
            "Access Key ID",
            value=st.session_state.aws_access_key,
            type="password"
        )
    
    with col2:
        new_secret_key = st.text_input(
            "Secret Access Key",
            value=st.session_state.aws_secret_key,
            type="password"
        )
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Save Configuration"):
            if new_access_key and new_secret_key:
                st.session_state.aws_access_key = new_access_key
                st.session_state.aws_secret_key = new_secret_key
                st.session_state.aws_configured = True
                st.success("✅ AWS credentials saved successfully!")
                st.rerun()
            else:
                st.error("❌ Please enter both Access Key ID and Secret Access Key")
    
    with col2:
        if st.button("🧪 Test Connection"):
            if new_access_key and new_secret_key:
                try:
                    # Test connection
                    test_ec2 = boto3.client(
                        "ec2",
                        region_name=st.session_state.region,
                        aws_access_key_id=new_access_key,
                        aws_secret_access_key=new_secret_key
                    )
                    test_ec2.describe_regions()
                    st.success("✅ Connection successful!")
                except Exception as e:
                    st.error(f"❌ Connection failed: {str(e)}")
            else:
                st.error("❌ Please enter credentials first")
    
    with col3:
        if st.button("🔄 Use Default"):
            st.session_state.aws_configured = False
            st.info("ℹ️ Switched to default AWS credentials")
            st.rerun()
    
    # Help Section
    st.markdown("---")
    st.subheader("ℹ️ How to Get AWS Credentials")
    st.markdown("""
    1. Go to AWS Console → IAM → Users
    2. Create a new user or select existing user
    3. Go to Security Credentials tab
    4. Create Access Key
    5. Copy Access Key ID and Secret Access Key
    6. Enter them above and click 'Save Configuration'
    """)
    st.caption("⚠️ Keep your credentials secure and never share them publicly.")

elif page == "Settings":
    st.header("Settings")
    new_region = st.selectbox("Region", ["ap-southeast-1", "us-east-1", "us-west-2"], index=0)
    new_type = st.selectbox("Instance Type", ["t2.micro", "t2.small", "t3.micro"], index=0)
    new_ami = st.text_input("AMI ID", value=st.session_state.ami_id)
    
    if st.button("Save Settings"):
        st.session_state.region = new_region
        st.session_state.instance_type = new_type
        st.session_state.ami_id = new_ami
        st.success("Settings saved!")
