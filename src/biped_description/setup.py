from setuptools import find_packages, setup

package_name = 'biped_description'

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
    maintainer='joel',
    maintainer_email='joel@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
	entry_points={
    	'console_scripts': [
       	 'biped_test = biped_description.biped_test:main',
        'biped_monitor = biped_description.biped_monitor:main',
        'biped_controller = biped_description.biped_controller:main',
        'biped_actuator = biped_description.biped_actuator:main',
    ],
	},
)
