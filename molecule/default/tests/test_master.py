"""Role testing files using testinfra."""
import testinfra.utils.ansible_runner
import os
testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]
).get_hosts("kube_master")


def test_namespace_is_created(host):
    command = r"""
    kubectl get ns | \
    grep -c istio-system"""
    with host.sudo():
        cmd = host.run(command)
        assert '1' in cmd.stdout


def test_kustomize_installed(host):
    with host.sudo():
        command = """ls -lrt /usr/bin | \
           grep -c 'kustomize'"""
        cmd = host.run(command)
    assert '1' in cmd.stdout
