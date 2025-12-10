from setuptools import setup

package_name = 'dobot_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='anagha',
    maintainer_email='anagha@example.com',
    description='ROS2 Dobot control package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'dobot_node = dobot_control.dobot_node:main',
        ],
    },
)

