from setuptools import find_packages, setup

package_name = 'turtlesim_keyboard_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vinoth',
    maintainer_email='your_email@example.com',
    description='Custom keyboard controller for turtlesim',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'keyboard_controller = turtlesim_keyboard_control.keyboard_controller:main',
        ],
    },
)
