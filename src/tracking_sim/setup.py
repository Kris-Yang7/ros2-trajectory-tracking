from setuptools import find_packages, setup

package_name = 'tracking_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='dev@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'circle_driver = tracking_sim.circle_driver:main',
            'odom_recorder = tracking_sim.odom_recorder:main',
            'tracking_error = tracking_sim.tracking_error_node:main',
            'error_recorder = tracking_sim.error_recorder:main'
        ],
    },
)
