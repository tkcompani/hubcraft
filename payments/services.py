import uuid

#generate ref for reserved user account
def account_reference_generator():
    prefix = "ac_ref_"
    suffix = str(uuid.uuid4())[3:11]

    code = prefix + suffix

    return code

