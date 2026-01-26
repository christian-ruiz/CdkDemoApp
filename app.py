#!/usr/bin/env python3

import aws_cdk as cdk

from cdk_demo_app.cdk_demo_app_stack import CdkDemoAppStack


app = cdk.App()
CdkDemoAppStack(app, "CdkDemoAppStack")

app.synth()
