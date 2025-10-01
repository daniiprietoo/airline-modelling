-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema de_flights
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema de_flights
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `de_flights` DEFAULT CHARACTER SET utf8 ;
USE `de_flights` ;

-- -----------------------------------------------------
-- Table `de_flights`.`airports`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `de_flights`.`airports` ;

CREATE TABLE IF NOT EXISTS `de_flights`.`airports` (
  `iata_code` INT NOT NULL,
  `name` VARCHAR(45) NOT NULL,
  `city` VARCHAR(45) NOT NULL,
  `state` VARCHAR(45) NOT NULL,
  `country` VARCHAR(45) NOT NULL,
  `lat` FLOAT NOT NULL,
  `long` FLOAT NOT NULL,
  PRIMARY KEY (`iata_code`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `de_flights`.`airlines`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `de_flights`.`airlines` ;

CREATE TABLE IF NOT EXISTS `de_flights`.`airlines` (
  `airline_id` INT NOT NULL,
  `name` VARCHAR(45) NOT NULL,
  `iata_code` VARCHAR(2) NOT NULL,
  PRIMARY KEY (`airline_id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `de_flights`.`date`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `de_flights`.`date` ;

CREATE TABLE IF NOT EXISTS `de_flights`.`date` (
  `date_id` INT NOT NULL,
  `full_datetime` DATETIME NOT NULL,
  `day` INT NOT NULL,
  `month` INT NOT NULL,
  `year` INT NOT NULL,
  `day_of_week` INT NULL,
  `is_holiday` TINYINT NULL,
  `quarter` INT NULL,
  PRIMARY KEY (`date_id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `de_flights`.`hour`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `de_flights`.`hour` ;

CREATE TABLE IF NOT EXISTS `de_flights`.`hour` (
  `hour_id` INT NOT NULL,
  `hour` INT NOT NULL,
  `minute` INT NOT NULL,
  PRIMARY KEY (`hour_id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `de_flights`.`fact flights`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `de_flights`.`fact flights` ;

CREATE TABLE IF NOT EXISTS `de_flights`.`fact flights` (
  `flight_id` INT NOT NULL,
  `flight_number` VARCHAR(45) NULL,
  `airline_id` INT NOT NULL,
  `airport_origin_id` INT NOT NULL,
  `airport_destination_id` INT NOT NULL,
  `scheduled_departure_date_id` INT NOT NULL,
  `scheduled_departure_hour_id` INT NULL,
  `scheduled_arrival_date_id` INT NULL,
  `scheduled_arrival_hour_id` INT NULL,
  `departure_delay` INT NULL,
  `arrival_delay` INT NULL,
  `air_system_delay` INT NOT NULL,
  `security_delay` INT NULL,
  `airline_delay` INT NULL,
  `late_aircraft_delay` INT NULL,
  `weather_delay` INT NULL,
  `air_time` INT NULL,
  `cancelled` TINYINT NULL,
  `diverted` TINYINT NULL,
  PRIMARY KEY (`flight_id`),
  INDEX `airport_origin_idx` (`airport_origin_id` ASC) VISIBLE,
  INDEX `airport_dest_idx` (`airport_destination_id` ASC) VISIBLE,
  INDEX `airline_fk_idx` (`airline_id` ASC) VISIBLE,
  INDEX `scheduled_departure_hour_fk_idx` (`scheduled_departure_date_id` ASC) VISIBLE,
  INDEX `scheduled_departure_hour_fk_idx1` (`scheduled_departure_hour_id` ASC) VISIBLE,
  INDEX `scheduled_arrival_date_fk_idx` (`scheduled_arrival_date_id` ASC) VISIBLE,
  INDEX `scheduled_arrival_hour_fk_idx` (`scheduled_arrival_hour_id` ASC) VISIBLE,
  CONSTRAINT `airport_origin_fk`
    FOREIGN KEY (`airport_origin_id`)
    REFERENCES `de_flights`.`airports` (`iata_code`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `airport_dest_fk`
    FOREIGN KEY (`airport_destination_id`)
    REFERENCES `de_flights`.`airports` (`iata_code`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `airline_fk`
    FOREIGN KEY (`airline_id`)
    REFERENCES `de_flights`.`airlines` (`airline_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `scheduled_departure_date_fk`
    FOREIGN KEY (`scheduled_departure_date_id`)
    REFERENCES `de_flights`.`date` (`date_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `scheduled_departure_hour_fk`
    FOREIGN KEY (`scheduled_departure_hour_id`)
    REFERENCES `de_flights`.`hour` (`hour_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `scheduled_arrival_date_fk`
    FOREIGN KEY (`scheduled_arrival_date_id`)
    REFERENCES `de_flights`.`date` (`date_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `scheduled_arrival_hour_fk`
    FOREIGN KEY (`scheduled_arrival_hour_id`)
    REFERENCES `de_flights`.`hour` (`hour_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
