from setuptools import find_packages, setup

package_name = 'arduino_ros_bridge'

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
    maintainer='luca',
    maintainer_email='145957795+Luca40mx@users.noreply.github.com',
    description='Serial bridge between ROS 2 and the Arduino Mega firmware',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'bridge = arduino_ros_bridge.bridge:main'
        ],
    },
)
