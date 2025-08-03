from setuptools import setup

package_name = 'supervision_ros2'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/supervision.launch.py']),
    ],
    install_requires=['setuptools', 'supervision', 'opencv-python', 'ultralytics', 'torch', 'torchvision'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='todo@todo.todo',
    description='ROS2 wrapper for the supervision computer vision library.',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'supervision_node = supervision_ros2.supervision_node:main'
        ],
    },
)
