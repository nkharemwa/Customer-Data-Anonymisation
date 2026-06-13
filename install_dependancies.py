%pip install scrubadub
%pip install scrubadub_address
%pip install scrubadub_stanford

# Install libpostal system dependency
%sudo apt-get update
%sudo apt-get install -y automake autoconf libtool pkg-config
%rm -rf libpostal # Clean up any previous attempts
%git clone https://github.com/openvenues/libpostal
%cd libpostal && ./bootstrap.sh
%cd libpostal && ./configure --datadir=$(pwd)/data
%cd libpostal && make -j$(nproc)
%cd libpostal && sudo make install
%sudo ldconfig

%pip install postal
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
