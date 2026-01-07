import boto3, os, sys, logging, datetime
from pathlib import Path
from botocore.exceptions import NoCredentialsError, ClientError

LOG_FILE = "app.log"
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def myfunction(file_path):
    logger = logging.getLogger(__name__)

    bucket_name = 'sample-backup-bucket-06012026'
    
    file_path = str(file_path)
    local_path = Path(file_path).exists()
    if not local_path:
        logger.error(f"The file {file_path} does not exist.")
        return
    
    s3_path = f'backup/{datetime.datetime.now().strftime("%Y/%m/%d")}/{Path(file_path).name}'
    print(s3_path)
    
    try:
        s3_client = boto3.client('s3')
        s3_client.upload_file(file_path, bucket_name, s3_path)
        logger.info(f"Uploaded {file_path} to s3://{bucket_name}/{s3_path}")
    except FileNotFoundError:
        logger.error(f"The file {file_path} was not found")
    except NoCredentialsError:
        logger.error("Credentials not available")
    except ClientError as e:
        logger.error(f"Failed to upload {file_path}: {e}")


if __name__ == "__main__":
    
    if not len(sys.argv) <= 2:
        logging.error("Argument count mismatched. Usage: python s3_backup_script.py <file_path>")
        sys.exit(1)
    file_path = sys.argv[1]
    myfunction(file_path)