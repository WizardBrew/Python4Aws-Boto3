import boto3
s3 = boto3.resource('s3')
s3.meta.client.upload_file(r"C:\Users\Wizard\OneDrive\Backedup\Desktop\Default Blog Template\index.html.txt" , 'wizardsbuck', 'index.html.txt')



# https://boto3.amazonaws.com/v1/documentation/api/latest/guide/iam-example-managing-users.html
