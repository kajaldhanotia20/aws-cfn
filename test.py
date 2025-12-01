from cfnlint.rules import CloudFormationLintRule, RuleMatch


class DeletionPolicyRetain(CloudFormationLintRule):
    """Errors if EC2 Instance DeletionPolicy is not Retain"""
    id = 'E9001'
    shortdesc = 'Errors if EC2 Instance DeletionPolicy is not Retain'
    description = 'Errors if EC2 Instance DeletionPolicy is not Retain'
    source_url = 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-deletionpolicy.html'
    tags = ['resources', 'deletionpolicy']

    def match(self, cfn):
        matches = []

        resources = cfn.get_resources([])
        for resourceName, resource in resources.items():
            if resource['Type'] == 'AWS::EC2::Instance' and resource['DeletionPolicy'] != 'Retain':
                matches.append(RuleMatch(['Resources', resourceName], 'Found EC2 instance missing DeletionPolicy of Retain'))

        return matches
