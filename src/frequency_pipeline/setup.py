from setuptools import find_packages, setup

package_name = 'frequency_pipeline'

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
    maintainer='hanif-ubuntu',
    maintainer_email='hanif-ubuntu@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
			'sensor = frequency_pipeline.sensor_node:main',
			'analyzer = frequency_pipeline.analyzer_node:main'
        ],
    },
)
