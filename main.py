import streamlit as st
import boto3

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

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Choose Action", ["Launch Instance", "Terminate Instance", "Settings"])

if page == "Launch Instance":
    st.header("Launch New Instance")
    st.info(f"Region: {st.session_state.region} | Type: {st.session_state.instance_type}")

    if st.button("🚀 Launch Instance"):
        if st.session_state.instance_id:
            st.warning("Already an active instance running!")
        else:
            try:
                ec2 = boto3.resource("ec2", region_name=st.session_state.region)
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
    
    if st.session_state.instance_id:
        if st.button("🗑️ Terminate Instance"):
            try:
                ec2 = boto3.resource("ec2", region_name=st.session_state.region)
                instance = ec2.Instance(st.session_state.instance_id)
                instance.terminate()
                st.session_state.instance_id = None
                st.success("Instance terminated!")
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.info("No active instance to terminate.")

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
